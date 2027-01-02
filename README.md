# RADAR

## A Reference Architecture for Governed and Accountable Agentic AI Systems

**Never Trust. Continuously Verify. Explicitly Authorize.**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24569653.svg)](https://doi.org/10.5281/zenodo.24569653)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

**Version:** 1.0

**Status:** Independent proposed reference architecture; not peer-reviewed or production validated

**Published:** November 26, 2026 by [CyberByKris](https://cyberbykris.com/radar/)

## Executive overview

Agentic AI introduces a security problem distinct from generated-content accuracy: software that interprets objectives can also invoke tools, delegate work, and change enterprise state. RADAR proposes a vendor-neutral reference architecture that separates reasoning, orchestration, evidence assessment, authorization, and execution.

The central proposition is that **intelligence and operational authority are separate concerns**. A persuasive explanation is not proof of correctness, and a correct conclusion is not permission to act.

RADAR complements commercial AI security platforms. It defines how identity and authorization, content inspection, policy enforcement, execution and resource controls, network security, and audit evidence work together to keep operational effects within an explicitly authorized purpose. Commercial platforms can provide individual or integrated controls. RADAR calls for revalidating their coverage as models, tools, infrastructure, and dependencies change.

## The governance problem

Human review of every operation creates delay and fatigue. Unrestricted autonomy creates unacceptable exposure to erroneous reasoning, compromised inputs, and excessive privilege. RADAR addresses this gap with bounded autonomy: preauthorized actions inside independently enforced limits, with escalation when those limits are exceeded.

It asks three separate questions:

1. What does the agent know?
2. What is it permitted to do?
3. What actually happened?

## Core architectural principles

- **Explicit authority:** Tie every consequential operation to a verifiable authorization basis, authenticated principal, resource, and purpose.
- **Independent enforcement:** Never make a model the sole mechanism deciding whether its own tool calls are permitted.
- **Least privilege:** Bound agent and workload capabilities by task, time, and resource.
- **Evidence transparency:** Distinguish source-supported information, corroborated findings, inference, and unresolved uncertainty.
- **Continuous verification:** Reevaluate authorization when context, policy, identity, risk, or target state changes materially.
- **Accountability:** Attribute execution to an actual workload identity and accountable organizational owner.
- **Safe degradation:** Use a defined restricted posture when policy, identity, or critical telemetry is unavailable.

## Reference architecture

[![RADAR conceptual logical architecture](docs/architecture/RADAR_Architecture.png)](docs/architecture/RADAR_Architecture.png)

The untrusted reasoning plane is separated from an independently controlled execution plane. A governance plane supplies policy decisions, an evidence plane supplies provenance, and a trust visibility plane exposes operational state. The proposed Agent Trust Center presents posture and exceptions; it is not itself the sole enforcement mechanism.

## Action-risk classification

| Class | Example | Default posture |
|---|---|---|
| A0 | Public information analysis | Allow within approved purpose and data boundaries |
| A1 | Authorized internal read | Scoped access, logging, and data handling controls |
| A2 | Bounded reversible change | Preauthorized playbook with limits and monitoring |
| A3 | Material production or external action | Explicit qualified human approval |
| A4 | Prohibited or unbounded operation | Deny; no agent override |

Classification depends on actual impact, including asset criticality, sensitivity, blast radius, reversibility, uncertainty, and regulatory obligations—not merely the tool name.

## Read the research

- [Complete white paper (PDF)](publications/RADAR_v1.0_White_Paper.pdf)
- [Complete white paper (Markdown)](docs/RADAR_v1.0_White_Paper.md)
- [Authoritative Zenodo publication](https://doi.org/10.5281/zenodo.24569653)
- [RADAR Supplement I: From Reference Architecture to Operational Validation](research/supplements/RADAR-SUP-2026-001.md)
- [Authoritative Supplement I publication on Zenodo](https://doi.org/10.5281/zenodo.25072520)
- [All published versions](https://doi.org/10.5281/zenodo.24569652)
- [CyberByKris RADAR Research Center](https://cyberbykris.com/radar/)

## Research publications

[January 2027 Research Impact Report — Research Engagement Baseline](research-impact/2027/CBK-RIR-2027-001.md)

| Publication | Version | Date | Authoritative record |
|---|---:|---|---|
| *RADAR: A Reference Architecture for Governed and Accountable Agentic AI Systems* | 1.0 | November 26, 2026 | [doi:10.5281/zenodo.24569653](https://doi.org/10.5281/zenodo.24569653) |
| *RADAR: From Reference Architecture to Operational Validation — Supplement I* | 1.0.0 | December 10, 2026 | [doi:10.5281/zenodo.25072520](https://doi.org/10.5281/zenodo.25072520) |
| *When AI Capabilities Outpace Enterprise Governance — Supplement II* | 1.0.0 | December 18, 2026 | [doi:10.5281/zenodo.25399477](https://doi.org/10.5281/zenodo.25399477) |
| *From Policy to Enforcement: Independent Runtime Authorization in Agentic AI Systems — Supplement III* | 1.0.0 | December 21, 2026 | [doi:10.5281/zenodo.25498778](https://doi.org/10.5281/zenodo.25498778) · [Report and evidence](research/supplements/RADAR-SUP-2026-003/REPORT.md) |
| *Governance Invariance: Preserving Authorized Operational Boundaries Across Evolving AI Systems — Supplement IV* | 1.0.0 | December 25, 2026 | [doi:10.5281/zenodo.25619501](https://doi.org/10.5281/zenodo.25619501) · [Report and evidence](research/supplements/RADAR-SUP-2026-004/REPORT.md) |
| *Protect What You Have: Governance Invariance Across Legacy Infrastructure Modernization — Supplement V* | 1.0.0 | December 29, 2026 | [doi:10.5281/zenodo.25757598](https://doi.org/10.5281/zenodo.25757598) · [Report and briefs](research/supplements/RADAR-SUP-2026-005/REPORT.md) |

Supplement I is a distinct research report related to, but not a new version of, the original RADAR publication. The RADAR v1.0 specification and its DOI-linked artifacts remain unchanged.

## Research reference registry

The [`research/reference-registry.json`](research/reference-registry.json) file is the authoritative source for independently maintained external research references and RADAR architectural alignment assessments. External sources remain distinct from original RADAR research and formal framework publications; inclusion does not imply endorsement or independent validation.

The dependency-free generator validates registry metadata and produces the static CyberByKris registry pages, per-reference assessments, public JSON, sitemap entries and LinkedIn approval packages. See [`research/README.md`](research/README.md) for the repeatable workflow.

## Implementation research

Implementation case studies evaluate bounded RADAR control claims against observed systems without changing the published RADAR v1.0 specification. See the [implementation research index](research/implementations/README.md) and [research supplements index](research/supplements/README.md).

## Research limitations

RADAR is an independent proposed conceptual reference architecture. It is not a commercial product, certified security solution, production-validated implementation, or formally adopted industry standard. Its effectiveness depends on implementation coverage, policy quality, identity integrity, telemetry reliability, and organizational governance.

## Citation

> Boehm, K. (2026). *RADAR: A Reference Architecture for Governed and Accountable Agentic AI Systems* (Version 1.0). CyberByKris. https://doi.org/10.5281/zenodo.24569653

Machine-readable citation metadata is available in [`CITATION.cff`](CITATION.cff).

## Contributing

Research feedback and architecture proposals are welcome through GitHub Issues. Community proposals remain proposals until reviewed and explicitly accepted into an official RADAR release. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

For security concerns, use GitHub's private vulnerability reporting when available; otherwise follow [`SECURITY.md`](SECURITY.md).

## Author and license

**Kris Boehm, CISSP**

Founder, CyberByKris<br>
Independent Cybersecurity &amp; AI Governance Researcher

ORCID: https://orcid.org/0009-0007-5973-9781

Research Center: https://cyberbykris.com/radar/

Published Research: https://doi.org/10.5281/zenodo.24569653

Copyright © 2026 Kris Boehm. The published research documentation and approved diagram are licensed under the [Creative Commons Attribution 4.0 International License](LICENSE).
