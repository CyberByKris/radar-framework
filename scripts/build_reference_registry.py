#!/usr/bin/env python3
"""Validate the authoritative RADAR reference registry and render static derivatives."""

from __future__ import annotations

import argparse
import copy
import html
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse


REPO_ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = REPO_ROOT / "research" / "reference-registry.json"
SCHEMA_PATH = REPO_ROOT / "research" / "reference-registry.schema.json"
SOCIAL_OUTPUT_DIR = REPO_ROOT / "research" / "generated-social"

REFERENCE_ID_RE = re.compile(r"^RADAR-REF-(\d{4})-(\d{3})$")
DOI_RE = re.compile(r"^10\.\d{4,9}/\S+$")
HASHTAG_RE = re.compile(r"^#[A-Za-z0-9]+$")

RELATIONSHIPS = {
    "Direct alignment",
    "Complementary",
    "Partial alignment",
    "Extends existing research",
    "Challenges existing assumptions",
    "Identifies research gaps",
    "Under evaluation",
}

STATUSES = {
    "Draft",
    "Research reviewed",
    "Approved",
    "Website published",
    "LinkedIn ready",
    "LinkedIn published",
}

REQUIRED_REFERENCE_FIELDS = {
    "reference_id",
    "publication_title",
    "publisher",
    "contributors",
    "publication_date",
    "review_date",
    "canonical_source_url",
    "doi",
    "source_classification",
    "relationships_to_radar",
    "architectural_principles_addressed",
    "research_summary",
    "architectural_implications",
    "limitations_or_conflicting_findings",
    "framework_impact",
    "review_status",
    "social_media",
}

OPTIONAL_REFERENCE_FIELDS = {
    "linkedin_publication_date",
    "linkedin_post_url",
}

REQUIRED_SOCIAL_FIELDS = {
    "linkedin_company_announcement",
    "technical_summary",
    "radar_relationship_summary",
    "canonical_assessment_url",
    "hashtags",
    "personal_repost_commentary",
}


class RegistryValidationError(ValueError):
    pass


def fail(message: str) -> None:
    raise RegistryValidationError(message)


def parse_date(value: object, field: str) -> date:
    if not isinstance(value, str):
        fail(f"{field} must be an ISO date string")
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        fail(f"{field} is not a valid ISO date: {value}")
        raise exc


def require_text(value: object, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        fail(f"{field} must be a non-empty string")
    return value.strip()


def require_https_url(value: object, field: str) -> str:
    url = require_text(value, field)
    parsed = urlparse(url)
    if parsed.scheme != "https" or not parsed.netloc:
        fail(f"{field} must be an absolute HTTPS URL: {url}")
    return url


def require_text_list(value: object, field: str, *, allow_empty: bool = False) -> list[str]:
    if not isinstance(value, list) or (not value and not allow_empty):
        fail(f"{field} must be a{' non-empty' if not allow_empty else ''} array")
    result = []
    for index, item in enumerate(value):
        result.append(require_text(item, f"{field}[{index}]"))
    return result


def reference_slug(reference_id: str) -> str:
    return reference_id.lower()


def assessment_url(reference_id: str) -> str:
    return f"https://cyberbykris.com/radar/research-alignment/{reference_slug(reference_id)}/"


def validate_registry(registry: object) -> dict:
    if not isinstance(registry, dict):
        fail("registry root must be an object")

    expected_root = {
        "schema_version",
        "registry_title",
        "maintainer",
        "last_updated",
        "disclaimer",
        "references",
    }
    missing_root = expected_root - registry.keys()
    extra_root = registry.keys() - expected_root
    if missing_root:
        fail(f"registry root is missing: {', '.join(sorted(missing_root))}")
    if extra_root:
        fail(f"registry root has unsupported fields: {', '.join(sorted(extra_root))}")
    if registry["schema_version"] != "1.0.0":
        fail("schema_version must be 1.0.0")

    require_text(registry["registry_title"], "registry_title")
    require_text(registry["maintainer"], "maintainer")
    last_updated = parse_date(registry["last_updated"], "last_updated")
    require_text(registry["disclaimer"], "disclaimer")

    references = registry["references"]
    if not isinstance(references, list) or not references:
        fail("references must be a non-empty array")

    seen_ids: set[str] = set()
    seen_urls: set[str] = set()
    for index, reference in enumerate(references):
        prefix = f"references[{index}]"
        if not isinstance(reference, dict):
            fail(f"{prefix} must be an object")

        missing = REQUIRED_REFERENCE_FIELDS - reference.keys()
        extra = reference.keys() - REQUIRED_REFERENCE_FIELDS - OPTIONAL_REFERENCE_FIELDS
        if missing:
            fail(f"{prefix} is missing: {', '.join(sorted(missing))}")
        if extra:
            fail(f"{prefix} has unsupported fields: {', '.join(sorted(extra))}")

        reference_id = require_text(reference["reference_id"], f"{prefix}.reference_id")
        match = REFERENCE_ID_RE.fullmatch(reference_id)
        if not match:
            fail(f"{prefix}.reference_id must match RADAR-REF-YYYY-NNN")
        if reference_id in seen_ids:
            fail(f"duplicate reference identifier: {reference_id}")
        seen_ids.add(reference_id)

        require_text(reference["publication_title"], f"{prefix}.publication_title")
        require_text(reference["publisher"], f"{prefix}.publisher")
        publication_date = parse_date(reference["publication_date"], f"{prefix}.publication_date")
        review_date = parse_date(reference["review_date"], f"{prefix}.review_date")
        if review_date < publication_date:
            fail(f"{reference_id} review_date precedes publication_date")
        if review_date > last_updated:
            fail(f"{reference_id} review_date is later than registry last_updated")
        if int(match.group(1)) != publication_date.year:
            fail(f"{reference_id} year must match publication_date year")

        contributors = reference["contributors"]
        if not isinstance(contributors, list):
            fail(f"{prefix}.contributors must be an array")
        for contributor_index, contributor in enumerate(contributors):
            contributor_prefix = f"{prefix}.contributors[{contributor_index}]"
            if not isinstance(contributor, dict) or set(contributor) != {"name", "role"}:
                fail(f"{contributor_prefix} must contain only name and role")
            require_text(contributor["name"], f"{contributor_prefix}.name")
            require_text(contributor["role"], f"{contributor_prefix}.role")

        source_url = require_https_url(reference["canonical_source_url"], f"{prefix}.canonical_source_url")
        if source_url in seen_urls:
            fail(f"duplicate canonical source URL: {source_url}")
        seen_urls.add(source_url)

        doi = reference["doi"]
        if doi is not None and (not isinstance(doi, str) or not DOI_RE.fullmatch(doi)):
            fail(f"{prefix}.doi must be null or a DOI beginning with 10.")

        require_text(reference["source_classification"], f"{prefix}.source_classification")
        relationships = require_text_list(reference["relationships_to_radar"], f"{prefix}.relationships_to_radar")
        if len(relationships) != len(set(relationships)):
            fail(f"{prefix}.relationships_to_radar contains duplicates")
        unsupported_relationships = set(relationships) - RELATIONSHIPS
        if unsupported_relationships:
            fail(f"{prefix}.relationships_to_radar has unsupported values: {', '.join(sorted(unsupported_relationships))}")

        principles = require_text_list(
            reference["architectural_principles_addressed"],
            f"{prefix}.architectural_principles_addressed",
        )
        if len(principles) != len(set(principles)):
            fail(f"{prefix}.architectural_principles_addressed contains duplicates")

        require_text(reference["research_summary"], f"{prefix}.research_summary")
        require_text_list(reference["architectural_implications"], f"{prefix}.architectural_implications")
        require_text_list(
            reference["limitations_or_conflicting_findings"],
            f"{prefix}.limitations_or_conflicting_findings",
        )
        require_text(reference["framework_impact"], f"{prefix}.framework_impact")

        status = reference["review_status"]
        if status not in STATUSES:
            fail(f"{prefix}.review_status has unsupported value: {status}")

        linkedin_publication_date = reference.get("linkedin_publication_date")
        linkedin_post_url = reference.get("linkedin_post_url")
        if status == "LinkedIn published":
            if linkedin_publication_date is None or linkedin_post_url is None:
                fail(f"{reference_id} LinkedIn published status requires publication date and post URL")
            parse_date(linkedin_publication_date, f"{prefix}.linkedin_publication_date")
            require_https_url(linkedin_post_url, f"{prefix}.linkedin_post_url")
        elif linkedin_publication_date is not None or linkedin_post_url is not None:
            fail(f"{reference_id} LinkedIn publication metadata requires LinkedIn published status")

        social = reference["social_media"]
        if not isinstance(social, dict):
            fail(f"{prefix}.social_media must be an object")
        missing_social = REQUIRED_SOCIAL_FIELDS - social.keys()
        extra_social = social.keys() - REQUIRED_SOCIAL_FIELDS
        if missing_social:
            fail(f"{prefix}.social_media is missing: {', '.join(sorted(missing_social))}")
        if extra_social:
            fail(f"{prefix}.social_media has unsupported fields: {', '.join(sorted(extra_social))}")
        require_text(social["linkedin_company_announcement"], f"{prefix}.social_media.linkedin_company_announcement")
        require_text(social["technical_summary"], f"{prefix}.social_media.technical_summary")
        require_text(social["radar_relationship_summary"], f"{prefix}.social_media.radar_relationship_summary")
        canonical_assessment_url = require_https_url(
            social["canonical_assessment_url"],
            f"{prefix}.social_media.canonical_assessment_url",
        )
        expected_url = assessment_url(reference_id)
        if canonical_assessment_url != expected_url:
            fail(f"{reference_id} canonical assessment URL must be {expected_url}")
        hashtags = require_text_list(social["hashtags"], f"{prefix}.social_media.hashtags")
        if len(hashtags) != len(set(hashtags)):
            fail(f"{prefix}.social_media.hashtags contains duplicates")
        if any(not HASHTAG_RE.fullmatch(tag) for tag in hashtags):
            fail(f"{prefix}.social_media.hashtags contains an invalid hashtag")
        require_text(social["personal_repost_commentary"], f"{prefix}.social_media.personal_repost_commentary")

    registry["references"] = sorted(references, key=lambda item: item["reference_id"])
    return registry


def esc(value: object) -> str:
    return html.escape(str(value), quote=True)


def format_date(value: str) -> str:
    return date.fromisoformat(value).strftime("%B %d, %Y").replace(" 0", " ")


def chips(values: list[str]) -> str:
    return "".join(f'<span class="alignment-chip">{esc(value)}</span>' for value in values)


def list_items(values: list[str]) -> str:
    return "".join(f"<li>{esc(value)}</li>" for value in values)


def contributors_text(reference: dict) -> str:
    if not reference["contributors"]:
        return "Not identified in source metadata"
    return "; ".join(f"{item['name']} ({item['role']})" for item in reference["contributors"])


def common_head(*, title: str, description: str, canonical: str, schema: dict, og_type: str = "article") -> str:
    schema_json = json.dumps(schema, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{esc(title)}</title>
    <meta name="description" content="{esc(description)}" />
    <link rel="canonical" href="{esc(canonical)}" />
    <meta property="og:title" content="{esc(title)}" />
    <meta property="og:description" content="{esc(description)}" />
    <meta property="og:type" content="{esc(og_type)}" />
    <meta property="og:url" content="{esc(canonical)}" />
    <meta property="og:image" content="https://cyberbykris.com/brand-identity/assets/cyberbykris-social-card.png" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="627" />
    <meta property="og:image:alt" content="CyberByKris — Advancing Cybersecurity, AI Governance and Digital Trust" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{esc(title)}" />
    <meta name="twitter:description" content="{esc(description)}" />
    <meta name="twitter:image" content="https://cyberbykris.com/brand-identity/assets/cyberbykris-social-card.png" />
    <meta name="author" content="CyberByKris" />
    <meta name="theme-color" content="#111315" />
    <link rel="preload" href="/assets/cyberbykris-logo.svg" as="image" />
    <link rel="stylesheet" href="/styles.css?v=radar-registry-20261203" />
    <script type="application/ld+json">{schema_json}</script>
  </head>"""


def site_header() -> str:
    return """  <body>
    <header class="site-header site-header--solid" id="top">
      <a class="brand" href="/" aria-label="CyberByKris home">
        <img src="/assets/cyberbykris-logo.svg" alt="CyberByKris" />
      </a>
      <nav class="site-nav" aria-label="Primary navigation">
        <a aria-current="page" href="/radar/">RADAR Research</a>
        <a href="/security-briefs/">Security Briefs</a>
        <a href="/resources/">Security Resources</a>
        <a href="/#frameworks">Frameworks</a>
        <a href="/#about">About</a>
        <a href="/#contact">Contact</a>
      </nav>
    </header>"""


def site_footer() -> str:
    return """    <footer class="site-footer">
      <a class="footer-brand" href="/" aria-label="CyberByKris home">
        <img src="/assets/cyberbykris-logo.svg" alt="CyberByKris" />
      </a>
      <div class="site-footer__meta">
        <a class="orcid-link orcid-link--compact" href="https://orcid.org/0009-0007-5973-9781" target="_blank" rel="me noopener noreferrer" aria-label="Kris Boehm ORCID iD">
          <img src="/assets/orcid-id.png" alt="" width="16" height="16" />
          <span>ORCID iD</span>
        </a>
        <p>&copy; <span id="year"></span> Kris Boehm. RADAR research licensed under CC BY 4.0.</p>
      </div>
    </footer>
    <script src="/script.js?v=radar-20261126"></script>
  </body>
</html>
"""


def render_index(registry: dict) -> str:
    cards = []
    for reference in registry["references"]:
        slug = reference_slug(reference["reference_id"])
        cards.append(
            f"""        <article class="alignment-card" id="{esc(slug)}">
          <div class="alignment-card__meta">
            <span class="alignment-id">{esc(reference['reference_id'])}</span>
            <span class="alignment-status">{esc(reference['review_status'])}</span>
          </div>
          <h2>{esc(reference['publication_title'])}</h2>
          <p class="alignment-source">External source: {esc(reference['publisher'])} · {esc(format_date(reference['publication_date']))}</p>
          <div class="alignment-chips" aria-label="Relationship to RADAR">{chips(reference['relationships_to_radar'])}</div>
          <p>{esc(reference['research_summary'])}</p>
          <div class="resource-actions">
            <a class="button button--dark" href="/radar/research-alignment/{esc(slug)}/">Read assessment</a>
            <a class="button button--secondary" href="{esc(reference['canonical_source_url'])}" target="_blank" rel="noopener noreferrer">Open original source</a>
          </div>
        </article>"""
        )

    description = "Version-controlled external research references and documented architectural alignment assessments maintained independently by CyberByKris."
    schema = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": registry["registry_title"],
        "description": description,
        "url": "https://cyberbykris.com/radar/research-alignment/",
        "publisher": {
            "@type": "Organization",
            "@id": "https://cyberbykris.com/#organization",
            "name": "CyberByKris",
        },
        "isPartOf": {
            "@type": "ScholarlyArticle",
            "name": "RADAR: A Reference Architecture for Governed and Accountable Agentic AI Systems",
            "identifier": "https://doi.org/10.5281/zenodo.24569653",
        },
    }
    return (
        common_head(
            title="Research & Industry Alignment | RADAR | CyberByKris",
            description=description,
            canonical="https://cyberbykris.com/radar/research-alignment/",
            schema=schema,
            og_type="website",
        )
        + "\n"
        + site_header()
        + f"""

    <main class="radar-main alignment-main">
      <section class="alignment-hero" aria-labelledby="alignment-title">
        <div class="alignment-hero__content">
          <p class="eyebrow">RADAR Research Center</p>
          <h1 id="alignment-title">Research &amp; Industry Alignment</h1>
          <p>External research references and documented architectural assessments maintained independently by CyberByKris.</p>
        </div>
      </section>

      <section class="section" aria-labelledby="registry-purpose-title">
        <div class="radar-two-column">
          <div class="section__header">
            <p class="eyebrow">Reference registry</p>
            <h2 id="registry-purpose-title">Evidence-aware comparison without implied endorsement.</h2>
          </div>
          <div class="copy">
            <p>{esc(registry['disclaimer'])}</p>
            <p>The registry can document alignment, complementary findings, challenges and research gaps. Formal RADAR releases remain separate, versioned publications.</p>
            <a class="text-link" href="/radar/">Return to the RADAR Research Center</a>
          </div>
        </div>
      </section>

      <section class="section section--focus alignment-list" aria-labelledby="registered-references-title">
        <div class="section__header">
          <p class="eyebrow">Registered references</p>
          <h2 id="registered-references-title">Reviewed external sources</h2>
          <p>{len(registry['references'])} reference{'s' if len(registry['references']) != 1 else ''} in the current registry.</p>
        </div>
{chr(10).join(cards)}
      </section>
    </main>

"""
        + site_footer()
    )


def render_detail(reference: dict) -> str:
    reference_id = reference["reference_id"]
    slug = reference_slug(reference_id)
    canonical = assessment_url(reference_id)
    description = reference["social_media"]["technical_summary"]
    schema = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": f"RADAR research alignment assessment: {reference['publication_title']}",
        "description": description,
        "datePublished": reference["review_date"],
        "dateModified": reference["review_date"],
        "mainEntityOfPage": canonical,
        "url": canonical,
        "image": "https://cyberbykris.com/brand-identity/assets/cyberbykris-social-card.png",
        "author": {
            "@type": "Organization",
            "@id": "https://cyberbykris.com/#organization",
            "name": "CyberByKris",
        },
        "publisher": {
            "@type": "Organization",
            "@id": "https://cyberbykris.com/#organization",
            "name": "CyberByKris",
        },
        "isBasedOn": reference["canonical_source_url"],
        "about": {
            "@type": "ScholarlyArticle",
            "name": "RADAR: A Reference Architecture for Governed and Accountable Agentic AI Systems",
            "identifier": "https://doi.org/10.5281/zenodo.24569653",
        },
    }
    if reference.get("linkedin_post_url"):
        schema["sameAs"] = reference["linkedin_post_url"]
    doi_value = (
        f'<a href="https://doi.org/{esc(reference["doi"])}">{esc(reference["doi"])}</a>'
        if reference["doi"]
        else "No DOI identified"
    )
    linkedin_metadata = ""
    linkedin_action = ""
    if reference.get("linkedin_publication_date") and reference.get("linkedin_post_url"):
        linkedin_metadata = (
            f'<div><dt>LinkedIn publication date</dt><dd>{esc(format_date(reference["linkedin_publication_date"]))}</dd></div>'
        )
        linkedin_action = (
            f'<a class="button button--secondary" href="{esc(reference["linkedin_post_url"])}" '
            'target="_blank" rel="noopener noreferrer">View LinkedIn post</a>'
        )
    return (
        common_head(
            title=f"{reference_id}: {reference['publication_title']} | CyberByKris",
            description=description,
            canonical=canonical,
            schema=schema,
        )
        + "\n"
        + site_header()
        + f"""

    <main class="radar-main alignment-main">
      <section class="alignment-hero alignment-hero--detail" aria-labelledby="assessment-title">
        <div class="alignment-hero__content">
          <p class="eyebrow">External research assessment / {esc(reference_id)}</p>
          <h1 id="assessment-title">{esc(reference['publication_title'])}</h1>
          <p>{esc(reference['publisher'])} · Published {esc(format_date(reference['publication_date']))} · Reviewed {esc(format_date(reference['review_date']))}</p>
          <div class="alignment-chips" aria-label="Relationship to RADAR">{chips(reference['relationships_to_radar'])}</div>
        </div>
      </section>

      <section class="section" aria-labelledby="source-metadata-title">
        <div class="section__header">
          <p class="eyebrow">Source record</p>
          <h2 id="source-metadata-title">Verified publication metadata</h2>
        </div>
        <dl class="alignment-metadata">
          <div><dt>Reference identifier</dt><dd>{esc(reference_id)}</dd></div>
          <div><dt>Publisher</dt><dd>{esc(reference['publisher'])}</dd></div>
          <div><dt>Authors or presenters</dt><dd>{esc(contributors_text(reference))}</dd></div>
          <div><dt>Publication date</dt><dd>{esc(format_date(reference['publication_date']))}</dd></div>
          <div><dt>Review date</dt><dd>{esc(format_date(reference['review_date']))}</dd></div>
          <div><dt>Source classification</dt><dd>{esc(reference['source_classification'])}</dd></div>
          <div><dt>DOI</dt><dd>{doi_value}</dd></div>
          <div><dt>Review status</dt><dd><span class="alignment-status">{esc(reference['review_status'])}</span></dd></div>
          {linkedin_metadata}
        </dl>
        <div class="resource-actions">
          <a class="button button--primary" href="{esc(reference['canonical_source_url'])}" target="_blank" rel="noopener noreferrer">Read the original source</a>
          <a class="button button--secondary" href="/radar/research-alignment/">View all references</a>
          <a class="button button--secondary" href="/radar/">RADAR Research Center</a>
          {linkedin_action}
        </div>
      </section>

      <section class="section section--focus" aria-labelledby="research-summary-title">
        <div class="radar-two-column">
          <div class="section__header">
            <p class="eyebrow">Research summary</p>
            <h2 id="research-summary-title">What the external source reports</h2>
          </div>
          <div class="copy"><p>{esc(reference['research_summary'])}</p></div>
        </div>
      </section>

      <section class="section" aria-labelledby="radar-relationship-title">
        <div class="section__header">
          <p class="eyebrow">Relationship to RADAR</p>
          <h2 id="radar-relationship-title">Conceptual mapping, not independent validation</h2>
          <p>{esc(reference['social_media']['radar_relationship_summary'])}</p>
        </div>
        <h3>Architectural principles addressed</h3>
        <div class="alignment-chips">{chips(reference['architectural_principles_addressed'])}</div>
        <h3 class="alignment-subheading">Architectural implications</h3>
        <ul class="alignment-findings">{list_items(reference['architectural_implications'])}</ul>
      </section>

      <section class="section section--focus" aria-labelledby="limitations-title">
        <div class="alignment-limitations">
          <p class="eyebrow">Limitations and conflicting findings</p>
          <h2 id="limitations-title">What this reference does not establish</h2>
          <ul class="alignment-findings">{list_items(reference['limitations_or_conflicting_findings'])}</ul>
        </div>
      </section>

      <section class="section" aria-labelledby="framework-impact-title">
        <div class="radar-two-column">
          <div class="section__header">
            <p class="eyebrow">Framework impact</p>
            <h2 id="framework-impact-title">Published RADAR v1.0.0 remains unchanged</h2>
          </div>
          <div class="copy">
            <p>{esc(reference['framework_impact'])}</p>
            <p class="alignment-integrity-note">This assessment is maintained by CyberByKris. It does not represent a statement by {esc(reference['publisher'])} about RADAR.</p>
          </div>
        </div>
      </section>
    </main>

"""
        + site_footer()
    )


def render_social_markdown(reference: dict) -> str:
    social = reference["social_media"]
    hashtags = " ".join(social["hashtags"])
    if reference.get("linkedin_publication_date") and reference.get("linkedin_post_url"):
        publication_record = f"""## Publication record

Published manually on {format_date(reference['linkedin_publication_date'])}.

LinkedIn post: {reference['linkedin_post_url']}

No automated LinkedIn publication action was performed."""
    else:
        publication_record = """## Publication control

This package is generated for review. It must not be published automatically. Website deployment and LinkedIn publication require separate explicit authorization."""
    return f"""<!-- Generated from research/reference-registry.json. Do not edit directly. -->
# {reference['reference_id']} LinkedIn Publication Package

**Reference:** {reference['publication_title']}

**Status:** {reference['review_status']}

**Canonical assessment:** {social['canonical_assessment_url']}

## CyberByKris Company Page announcement

{social['linkedin_company_announcement']}

{hashtags}

## Concise technical summary

{social['technical_summary']}

## Relationship to RADAR

{social['radar_relationship_summary']}

## Suggested personal repost commentary

{social['personal_repost_commentary']}

{publication_record}
"""


def public_registry(registry: dict) -> dict:
    public_copy = copy.deepcopy(registry)
    for reference in public_copy["references"]:
        reference.pop("social_media", None)
        reference["assessment_url"] = assessment_url(reference["reference_id"])
    return public_copy


def render_sitemap(current: str, references: list[dict]) -> str:
    start_marker = "  <!-- RADAR-REFERENCE-REGISTRY:START -->"
    end_marker = "  <!-- RADAR-REFERENCE-REGISTRY:END -->"
    generated_urls = ["https://cyberbykris.com/radar/research-alignment/"]
    generated_urls.extend(assessment_url(item["reference_id"]) for item in references)
    block = "\n".join(
        [start_marker]
        + [f"  <url><loc>{esc(url)}</loc></url>" for url in generated_urls]
        + [end_marker]
    )
    marker_pattern = re.compile(
        rf"{re.escape(start_marker)}.*?{re.escape(end_marker)}",
        re.DOTALL,
    )
    if marker_pattern.search(current):
        return marker_pattern.sub(block, current)
    if "</urlset>" not in current:
        fail("website sitemap.xml does not contain </urlset>")
    return current.replace("</urlset>", f"{block}\n</urlset>")


def expected_outputs(registry: dict, site_root: Path) -> dict[Path, str]:
    outputs: dict[Path, str] = {}
    public_root = site_root / "radar" / "research-alignment"
    outputs[public_root / "index.html"] = render_index(registry)
    outputs[public_root / "registry.json"] = json.dumps(
        public_registry(registry),
        ensure_ascii=False,
        indent=2,
    ) + "\n"
    for reference in registry["references"]:
        slug = reference_slug(reference["reference_id"])
        outputs[public_root / slug / "index.html"] = render_detail(reference)
        outputs[SOCIAL_OUTPUT_DIR / f"{reference['reference_id']}.md"] = render_social_markdown(reference)

    sitemap_path = site_root / "sitemap.xml"
    if not sitemap_path.is_file():
        fail(f"website sitemap not found: {sitemap_path}")
    outputs[sitemap_path] = render_sitemap(sitemap_path.read_text(encoding="utf-8"), registry["references"])
    return outputs


def write_outputs(outputs: dict[Path, str]) -> None:
    for path, content in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        print(f"wrote {path}")


def check_outputs(outputs: dict[Path, str]) -> None:
    stale = []
    for path, content in outputs.items():
        if not path.is_file() or path.read_text(encoding="utf-8") != content:
            stale.append(path)
    if stale:
        for path in stale:
            print(f"stale or missing: {path}", file=sys.stderr)
        raise SystemExit(1)
    print(f"validated {len(outputs)} deterministic generated files")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--site-root",
        type=Path,
        default=REPO_ROOT.parent / "cyberbykris-site",
        help="Path to the CyberByKris static website repository",
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="write deterministic generated outputs")
    mode.add_argument("--check", action="store_true", help="verify generated outputs are current")
    args = parser.parse_args()

    try:
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
            fail("reference-registry.schema.json is not the expected JSON Schema draft")
        registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        registry = validate_registry(registry)
        outputs = expected_outputs(registry, args.site_root.resolve())
        if args.write:
            write_outputs(outputs)
            print(f"validated {len(registry['references'])} unique reference record(s)")
        else:
            check_outputs(outputs)
            print(f"validated {len(registry['references'])} unique reference record(s)")
        return 0
    except (OSError, json.JSONDecodeError, RegistryValidationError) as exc:
        print(f"registry build failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
