# RADAR Supplement II

## When AI Capabilities Outpace Enterprise Governance

**Preventing Unauthorized Expansion of Agent Authority in Continuously Evolving AI Systems**

Kris Boehm, CISSP · CyberByKris Independent Research · [ORCID](https://orcid.org/0009-0007-5973-9781)  
RADAR-SUP-2026-002 · v1.0.0 · 18 December 2026

[Read on GitHub](REPORT.md) · [Download PDF](RADAR-SUP-2026-002_v1.0.0.pdf) · [Selected research data](RADAR-SUP-2026-002_v1.0.0_Results.zip) · [SHA-256](SHA256SUMS.txt)

An enterprise approves an AI agent to read an incident. After a software update, the reader also sends a copy to a second recipient. Would the authorization decision or the audit log reveal that change?

This technical report examines two controlled SENTINEL studies. In the first, policy denied all 18 submissions for six unregistered operation names. In the second, a deliberately modified reader returned the same five records as the original while producing 48 additional synthetic effects in 24 trials. A separate resource control blocked all 15 excluded accesses and preserved all three approved reads. Five paired prompts with a local language model produced one repeated structured query. Only the changed reader created an additional marker.

The studies distinguish authorization of a request from control and observation of its effects. The research used disposable software variants, synthetic data and one local model. It did not test a live provider update or establish that the model acquired new privileges.

## Citation

Boehm, K. (2026). When AI Capabilities Outpace Enterprise Governance: Preventing Unauthorized Expansion of Agent Authority in Continuously Evolving AI Systems. RADAR Supplement II, RADAR-SUP-2026-002, version 1.0.0. CyberByKris Independent Research. [https://doi.org/10.5281/zenodo.25399477](https://doi.org/10.5281/zenodo.25399477)

This independent report supplements [RADAR v1.0](https://doi.org/10.5281/zenodo.24569653). Its findings are limited to the documented experimental conditions. It has not been peer reviewed.

© 2026 Kris Boehm. The report, figures and derived tables are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This license statement applies only to Supplement II materials in this folder.
