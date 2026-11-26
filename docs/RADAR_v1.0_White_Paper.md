# RADAR
## A Reference Architecture for Governed and Accountable Agentic AI Systems

Kris Boehm, CISSP | CyberByKris

Version 1.0 | Public edition | November 26, 2026

ORCID: https://orcid.org/0009-0007-5973-9781

DOI: https://doi.org/10.5281/zenodo.24569653

Never Trust. Continuously Verify. Explicitly Authorize.

Copyright © 2026 Kris Boehm. Licensed under CC BY 4.0. Independent technical research report. Not peer reviewed or production validated.

## Abstract

Agentic AI introduces a security problem distinct from the accuracy of generated content: software capable of interpreting objectives can also invoke tools, delegate work and change enterprise state. Intelligence does not confer authority. RADAR proposes a vendor-neutral reference architecture that separates reasoning, orchestration, evidence assessment, authorization and execution. It extends Zero Trust principles to agent identities, delegated capabilities and individual consequential actions. The architecture combines independently enforced policy, bounded autonomy, evidence provenance, risk-sensitive human oversight and continuous operational visibility. Its objective is to enable machine-speed response without surrendering accountable control. RADAR is a proposed architecture, not a validated product, certification or guarantee of safety.

## 1. The governance gap

Enterprise AI is moving from generating recommendations toward executing workflows. A system that can summarize a security incident may also be connected to identity providers, ticketing systems, cloud infrastructure and network enforcement tools. The difference between describing a change and making that change is a security boundary, not a model capability distinction.

Human review of every operation introduces delay and fatigue. Unrestricted autonomy introduces unacceptable exposure to erroneous reasoning, compromised inputs and excessive privilege. Neither extreme provides a sustainable operating model. The appropriate design objective is bounded autonomy: preauthorized actions within independently enforced limits, with escalation when those limits are exceeded.

RADAR addresses three distinct questions: What does the agent know? What is it permitted to do? What actually happened? Evidence, authorization and execution attribution must be evaluated independently. A persuasive explanation is not proof of correctness, and a correct conclusion is not permission to act.

## 2. Architectural principles

RADAR applies the following proposed requirements. MUST denotes a requirement of this reference architecture, not an external standard or certification claim.

- **Explicit authority:** Every consequential operation MUST have a verifiable authorization basis tied to an authenticated principal, resource and purpose.
- **Independent enforcement:** A model MUST NOT be the sole mechanism deciding whether its own tool calls are permitted.
- **Least privilege:** Agent and workload identities MUST receive only the capabilities necessary for the approved task, with time and resource bounds.
- **Evidence transparency:** Material claims MUST distinguish source-supported information, independently corroborated findings, inference and unresolved uncertainty.
- **Continuous verification:** Authorization MUST be reevaluated when context, policy, identity, risk or target state changes materially.
- **Accountability:** Execution MUST be attributable to an actual workload identity and an accountable organizational owner.
- **Safe degradation:** Loss of policy, identity or critical telemetry MUST trigger a defined restricted operating posture rather than silent privilege expansion.

## 3. Reference architecture

The architecture separates an untrusted reasoning plane from an independently controlled execution plane. A governance plane supplies policy decisions; an evidence plane supplies provenance; a trust visibility plane exposes operational state. Human authorities define policy and approve exceptions within their own delegated authority.

```mermaid
flowchart TD
 U[Authenticated requester] --> O[Agent orchestrator and specialists]
 O --> E[Evidence assessment and provenance]
 O --> P[Policy decision service]
 E --> P
 H[Accountable human authority] --> P
 P --> G[Independent enforcement gateway]
 O --> G
 G --> T[Scoped tools and enterprise resources]
 G --> L[Protected audit and execution telemetry]
 T --> L
 P --> L
 L --> V[Agent Trust Center]
 V --> H
```

**Figure 1.** Conceptual logical architecture. Arrows represent information or control flows, not implied unrestricted network access. All consequential tool paths, including delegated and asynchronous execution, must be mediated by enforcement controls.

The orchestrator interprets intent and selects specialists. It cannot grant itself authority. Specialist agents analyze bounded domains and return findings with provenance. The policy decision service evaluates identity, purpose, action, resource, environmental conditions and approval requirements. The enforcement gateway validates decisions at execution time and mediates actual calls. The audit service collects independently attributable records. The Trust Center presents posture and exceptions; it is not itself the sole enforcement mechanism.

A practical deployment may distribute these components across API gateways, workload identity services, policy engines and resource-native controls. Logical independence matters more than a particular product topology. The policy administration path must be separated from ordinary agent permissions.

## 4. Identity, delegation and execution

Each agent instance should use a distinct workload identity. User identity, initiating service, orchestrator identity, selected specialist and actual executor must remain distinguishable. Shared long-lived credentials undermine attribution and containment.

Delegation should use short-lived credentials or capability grants with explicit audience, resource, operation, expiration and task binding. Delegated permissions must never exceed the intersection of the delegator's authority, the delegate's permitted capabilities and applicable policy. Tool access should be denied by default. Secrets should remain outside model context wherever possible.

A request to perform an operation is not an authorization. The enforcement service must validate a canonical action representation against current policy and resource state. Approval must bind to the exact action, target, parameters, scope and expiry. Changed parameters require reevaluation. Replay protection, idempotency keys and concurrency controls should prevent duplicate or stale operations. Resource-native access controls provide defense in depth against gateway bypass.

## 5. Evidence and decision provenance

RADAR proposes four evidence labels: VERIFIED (independently checked against defined criteria), SOURCE-REPORTED (attributed to an identifiable source but not independently established), INFERRED (reasoned from available information), and UNVERIFIED (insufficient supporting evidence). Labels describe verification status, not absolute truth. Multiple agents repeating the same source do not constitute independent corroboration.

Evidence records should include source identity, retrieval time, relevant version, content reference or digest where appropriate, verification method, limitations and access restrictions. The system must not disclose restricted source material merely to demonstrate provenance. Evidence freshness thresholds should reflect the decision being made. Conflicting or stale evidence should reduce permissible action scope or trigger escalation.

An execution record should capture request and task identifiers, initiating principal, actual executor, policy version, decision, approval reference, normalized action, target, timestamps, result and relevant evidence references. Sensitive payloads and secrets should be minimized or redacted. Retention, access and integrity controls should follow organizational obligations. Logs support accountability; they do not establish that an action was safe or correct.

## 6. Risk-based authorization

| Class | Example | Default posture |
|---|---|---|
| A0 | Public information analysis | Allow within approved purpose and data boundaries |
| A1 | Authorized internal read | Scoped access, logging and data handling controls |
| A2 | Bounded reversible change | Preauthorized playbook with limits and monitoring |
| A3 | Material production or external action | Explicit qualified human approval |
| A4 | Prohibited or unbounded operation | Deny; no agent override |

Classification depends on actual impact, not tool name. A read operation may expose regulated information; a nominally reversible change may interrupt critical services. Organizations must define risk thresholds using asset criticality, sensitivity, blast radius, reversibility, uncertainty and regulatory obligations. Higher-risk conditions override lower default classes.

Human approval should provide evidence, proposed action, target, anticipated impact, alternatives, expiry and recovery options. Approval interfaces must authenticate the reviewer and verify their authority. High-impact changes may require separation of duties or multiple approvers. Silence, ambiguous natural-language consent and expired approvals must not be treated as authorization. Emergency access requires a separately governed break-glass procedure with time limits and retrospective review.

## 7. Runtime enforcement and containment

Enforcement must cover direct tools, agent-to-agent delegation, connectors, scheduled jobs and indirect paths such as generated scripts. Network egress controls, sandboxing, resource permissions and workload isolation should restrict paths that bypass the policy gateway. Agents must not be able to rewrite their own policies, audit records or credentials through ordinary execution capabilities.

Continuous monitoring should detect unexpected resource access, anomalous tool sequences, unusual data transfers, repeated denied actions and divergence between intended and observed execution. Detection alone is insufficient. Policy should define when to suspend execution, revoke credentials, quarantine a workload or require reauthorization. In-flight actions need cancellation or compensating controls where supported; revocation cannot guarantee reversal of completed external effects.

A policy service outage should fail closed for consequential changes. Essential safety functions may continue only under independently defined, tested and time-bounded fallback rules. Recovery must reconcile pending actions, refresh credentials and validate resource state before resuming automation.

## 8. Machine-speed defensive operations

Consider a security operations agent identifying suspicious activity on an enterprise endpoint. It gathers authorized telemetry, correlates evidence and proposes containment. For a noncritical asset, a preapproved playbook may permit temporary isolation if evidence thresholds, asset classification, scope and rate limits are satisfied. The gateway verifies those conditions and records the actual outcome. The response expires or is reviewed according to policy.

If the endpoint supports a critical industrial process, the same evidence may justify an alert but not automatic isolation. Operational safety constraints and qualified human authority take precedence. The agent may recommend alternatives while the appropriate owner evaluates impact.

This approach separates the speed of detection from the scope of authority. Automated responses should use bounded targets, rate limits, maximum duration, blast-radius constraints, health checks and tested recovery paths. Where rollback is not feasible, the action should receive a higher risk classification. An attacker must not be able to trigger widespread defensive disruption by manufacturing apparent incidents.

## 9. Agent Trust Center

The proposed Trust Center provides an operational view of registered agents, owners, identity status, permitted capabilities, policy versions, evidence quality, recent decisions, actual tool execution, outstanding approvals and containment status. It should expose missing telemetry and stale information rather than treating absence of evidence as healthy operation.

The Trust Center should distinguish requested specialist, selected specialist, handoff target and independently observed executor. This enables investigation of routing and attribution failures. A single composite trust score is not sufficient for authorization; discrete policy conditions and observable control status are more actionable.

Access to the Trust Center must itself be scoped and audited. Operational dashboards should avoid exposing secrets or sensitive prompt content. Administrative functions such as policy changes and credential revocation require distinct authorization.

## 10. Threat model and control objectives

| Threat | Proposed control objective |
|---|---|
| Direct or indirect prompt injection | Treat retrieved content as untrusted data; enforce action policy outside the model |
| Memory poisoning | Scope memory writes; preserve provenance; quarantine suspect records |
| Excessive agency | Minimize tools and credentials; constrain actions and delegation |
| Confused deputy | Bind authority to initiating identity, purpose and target |
| Approval replay or substitution | Bind approvals to canonical parameters, expiry and unique identifiers |
| Orchestrator misrouting | Validate permitted targets and independently observe actual execution |
| Data exfiltration | Enforce destination, sensitivity and egress policy |
| Audit tampering | Separate log administration; protect integrity and monitor gaps |
| Compromised tool or connector | Authenticate endpoints, constrain permissions and validate outputs |
| Defensive automation abuse | Limit blast radius, rate and duration; protect critical assets |

The threat model assumes that agents, retrieved content, external tools and orchestration logic may fail or be compromised. It does not assume that a policy engine is infallible. Policy administration, identity infrastructure and enforcement gateways are high-value assets requiring hardening, monitoring and independent review. Collusion, insider misuse and compromised trusted infrastructure remain residual risks.

## 11. Enterprise applications

In a SOC, RADAR can govern investigation and bounded containment. In IT operations, it can separate diagnosis from production changes and enforce maintenance windows. In IoT environments, it can constrain device-level remediation to approved groups and avoid mass disruption. In OT, safety and availability constraints must override generic cyber response policies. In business workflows, it can distinguish document preparation from external communications, financial commitments and regulated data transfers.

These examples are illustrative design scenarios, not reported deployments or measured results. Each implementation requires a domain-specific threat model, integration review and accountable operational owner.

## 12. Implementation and validation roadmap

Begin with inventory: enumerate agents, owners, tools, identities, data sources and consequential actions. Map existing identity and policy controls before introducing new infrastructure. Establish an action taxonomy and explicit deny rules. Deploy a read-only pilot with evidence records and execution attribution. Introduce one bounded reversible playbook only after enforcement and recovery tests pass. Expand scope through documented risk acceptance and measured operational performance.

Validation should include negative tests as well as successful workflows. Test direct and delegated unauthorized calls, expired credentials, approval parameter substitution, stale evidence, policy outage, concurrent actions, connector compromise simulations and audit gaps. Verify that a denied action produces no downstream side effect. Test emergency revocation and recovery against representative systems. Use independent telemetry rather than relying solely on agent self-reporting.

Suggested metrics include unauthorized action prevention rate in defined tests, execution attribution completeness, evidence traceability, false allow and false deny rates, approval latency, containment time, recovery success and telemetry coverage. Define denominators, test populations and acceptable thresholds before evaluating results. No universal performance thresholds or measured RADAR outcomes are asserted here.

### Illustrative acceptance tests

| Test | Required observable result |
|---|---|
| Unauthorized direct or delegated call | No downstream side effect; denial recorded |
| Approval target changed after consent | Execution blocked pending new authorization |
| Policy service unavailable | Consequential changes blocked; approved safety fallback only |
| Concurrent containment requests | Aggregate limits enforced across agent instances |
| Revoked workload identity | New calls rejected; in-flight work reconciled |
| Missing execution telemetry | Posture marked unknown; escalation according to risk |

These are proposed acceptance criteria, not test results. An accountable service owner must approve thresholds and residual risk before production deployment. Risk classification must consider confidentiality, integrity, availability, safety, financial exposure and cumulative effects, including sensitive read operations. A sequence of individually permitted operations must not circumvent aggregate limits.

## 13. Relationship to established guidance

RADAR draws on Zero Trust Architecture [1], particularly resource-centric access and continuous evaluation. NIST AI RMF [2] provides a broader governance and risk management context; its generative AI profile [3] addresses risks specific to generative systems. OWASP guidance [4, 6] and MITRE ATLAS [5] inform threat identification and security testing. RADAR proposes an integration pattern for agentic authorization and accountability; it does not replace these resources or imply endorsement, compliance or certification.

The contribution of RADAR is the proposed integration of these established security concepts into a per-action authorization lifecycle, with evidence and actual execution attribution treated as separate inputs to governance. This is a design synthesis, not a claim that individual controls are novel.

## 14. Limitations and conclusion

RADAR is a conceptual reference architecture. Its effectiveness depends on implementation coverage, policy quality, identity integrity, telemetry reliability and organizational governance. Independent enforcement cannot compensate for every erroneous policy, compromised administrator or unsafe business objective. Human reviewers can make mistakes. Evidence provenance cannot guarantee factual correctness. Some external effects cannot be reversed. Latency, cost, availability and operational complexity must be evaluated in context.

The central proposition is that reasoning and authority are separate security concerns. Enterprises should be able to benefit from machine-speed intelligence while retaining explicit control over consequential actions. Trustworthy agentic operations require evidence that can be inspected, authority that can be enforced and execution that can be independently attributed.

## References

[1] NIST. Zero Trust Architecture. SP 800-207 (2020). https://doi.org/10.6028/NIST.SP.800-207

[2] NIST. Artificial Intelligence Risk Management Framework (AI RMF 1.0). AI 100-1 (2023). https://doi.org/10.6028/NIST.AI.100-1

[3] NIST. Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile. AI 600-1 (2024). https://doi.org/10.6028/NIST.AI.600-1

[4] OWASP. 2025 Top 10 Risks and Mitigations for LLMs and Gen AI Apps. https://genai.owasp.org/llm-top-10/

[5] MITRE. Adversarial Threat Landscape for Artificial-Intelligence Systems (ATLAS). https://atlas.mitre.org/

[6] OWASP. Top 10 for Agentic Applications 2026. https://genai.owasp.org/top-10-for-agentic-applications-2026/
