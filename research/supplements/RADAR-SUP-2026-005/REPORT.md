# RADAR Supplement V — Protect What You Have: Governance Invariance Across Legacy Infrastructure Modernization

[Research report PDF](RADAR-SUP-2026-005.pdf) · [Executive brief PDF](RADAR-SUP-2026-005-Executive-Research-Brief.pdf) · [Architecture overview PDF](RADAR-SUP-2026-005-Governance-Architecture-Overview.pdf) · [Citation](CITATION.cff) · [Rights](LICENSE.md)

*An Engineering Feasibility Study of Externally Enforced Governance During Enterprise Modernization*

[Kris Boehm](https://orcid.org/0009-0007-5973-9781) · CyberByKris Research Center · December 29, 2026 · RADAR-SUP-2026-005 · v1.0.0

[Zenodo DOI 10.5281/zenodo.25757598](https://doi.org/10.5281/zenodo.25757598)

A legacy application can restart successfully and still return an obsolete record. In a controlled migration, an authorized write changed a value from 10 to 11 on the replacement. After rollback, the restored application returned 11. Permissions stayed fixed, so the study leaves open whether a right revoked during migration would remain revoked.

Five bounded engineering cases on one trusted host demonstrated external authorization, selected resource checks, fixed-policy rollback and operation without AI. The verifier diagnosed nine specified alterations to copies of one record. Across 28 refusals, no unauthorized protected effect was observed on monitored paths. The ten formal hypotheses remain unevaluated. The study does not establish full governance invariance, municipal-scale performance, production readiness or superiority over conventional Zero Trust.

Independent technical research report. No external peer review. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) covers the three published research documents. Third-party rights remain intact.
