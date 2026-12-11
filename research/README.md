# RADAR Research Reference Registry

The registry records external research and industry sources assessed in relation to RADAR. External references remain distinct from original RADAR research and formally published framework artifacts.

## Authority model

`reference-registry.json` is the single authoritative registry. Public website pages, public JSON, sitemap entries and social-media approval content are deterministic derivatives of that file.

Inclusion does not mean that a source endorses RADAR, independently validates RADAR or has evaluated a RADAR implementation. Relationship classifications document CyberByKris's assessment of conceptual alignment, disagreement or research gaps.

## Add a reference

1. Verify the canonical source, publication metadata and DOI, if one exists.
2. Add one object to `reference-registry.json` using the next unique identifier in the form `RADAR-REF-YYYY-NNN`.
3. Record limitations, conflicting findings and framework impact. Do not treat conceptual alignment as empirical validation.
4. Add the LinkedIn Company Page draft, technical summary, RADAR relationship summary, canonical assessment URL, hashtags and optional personal repost commentary inside the same record. After manual publication, record `linkedin_publication_date` and `linkedin_post_url`.
5. Set `review_status` to the actual lifecycle state. Local preparation does not qualify as `Website published` or `LinkedIn published`.
6. Generate the static website derivatives:

   ```sh
   python3 scripts/build_reference_registry.py --site-root ../cyberbykris-site --write
   ```

7. Verify determinism and repository state:

   ```sh
   python3 scripts/build_reference_registry.py --site-root ../cyberbykris-site --check
   git status --short
   ```

The generator uses only the Python standard library. It validates required fields, allowed relationship and lifecycle values, identifier uniqueness, dates, HTTPS URLs, DOI syntax when present, social fields and expected assessment URLs.

## Publication lifecycle

- `Draft`
- `Research reviewed`
- `Approved`
- `Website published`
- `LinkedIn ready`
- `LinkedIn published`

No lifecycle transition publishes content automatically. Website deployment and LinkedIn publication require separate human authorization.

## Implementation case studies

Implementation studies are maintained separately from the external reference registry and from formal RADAR releases. They document observed controls, failures, corrections and limitations without revising RADAR v1.0.

- [Implementation research index](implementations/README.md)

## Research supplements

Research supplements synthesize bounded implementation evidence without revising the published RADAR v1.0 specification.

- [Research supplements index](supplements/README.md)
- [RADAR-SUP-2026-001](supplements/RADAR-SUP-2026-001.md)
