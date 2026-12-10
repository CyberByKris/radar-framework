# Governance Findings

## Demonstrated findings

### 1. Field-level policy must match the requested operation

A global completeness gate produced a false deny for Tags-only work because unrelated artist facts were unresolved. Scoping approval requirements to the exact selected fields removed unnecessary friction without weakening facts that actually supported a selected tag.

### 2. Supersession is part of least privilege

Renewing an expired or stopped batch must not leave parallel unexecuted authority active. The corrected workflow issued fresh authority only for never-attempted resources and revoked their superseded grants. Previously attempted or verified resources were not repeated.

### 3. External normalization belongs in verification policy

The external service could reorder tags. Ordered equality therefore produced an inaccurate failure signal. A field-specific comparison preserved exact membership while accepting order variation. This is not tolerance for drift: additions, removals and duplicates still fail.

### 4. Read-after-write ambiguity must not authorize another write

Delayed external visibility created an ambiguous post-state. The safe response was to stop, restore write-disable and perform later read-only reconciliation. Authorization to attempt one write did not become authorization to retry.

### 5. Operator feedback affects control integrity

Ambiguous rejection text and cross-page correction flows made legitimate recovery difficult. Specific failure conditions, expiry visibility and one clear next action improved compliance with the intended path. Explainability was operationally relevant, not cosmetic.

### 6. Validation must be shared across the lifecycle

Different tag-counting implementations allowed oversized payloads to pass early review. A shared validator aligned generation, approval display, simulation, preflight and request construction. The remaining dependency is continued alignment with external API rules.

## Evidence classification discipline

This study uses two complementary classifications. The research disposition is **Demonstrated**, **Observed**, **Inferred**, **Not tested** or **Known limitation**. When describing the supporting information itself, it uses RADAR's evidence labels: VERIFIED, SOURCE-REPORTED, INFERRED and UNVERIFIED.

- **Demonstrated:** a control produced the defined result under a test or completed workflow.
- **Observed:** an operational behavior occurred but was not necessarily a planned test.
- **Inferred:** a broader implication reasoned from the bounded evidence.
- **Not tested:** the capability or claim was outside the exercised workflow.
- **Known limitation:** a documented boundary that remains after completion.

- **VERIFIED:** independently checked against defined criteria, such as database aggregates, executed tests or a separate external read.
- **SOURCE-REPORTED:** attributed to an identifiable source but not independently established. Owner confirmations and external documentation remain source-bound unless separately checked.
- **INFERRED:** reasoned implications, including potential efficiency or discovery benefits.
- **UNVERIFIED:** claims without sufficient evidence, including increased audience engagement.

Repeated application records derived from the same external read are not independent corroboration. The final case therefore distinguishes persisted execution evidence from the separate read-only observation and does not convert analytics correlation into causation.

## Research implications

- Measure false denies and recovery effort alongside unauthorized-action prevention.
- Define semantic equality per field before production use.
- Treat authorization renewal, cancellation and supersession as first-class policy transitions.
- Design reconciliation before enabling an irreversible or externally ambiguous operation.
- Require end-to-end tests that cross UI, policy, transport and external-observation boundaries.

These are implementation findings, not changes to RADAR v1.0.

## Explicit non-findings

- **Not tested:** live rollback execution.
- **Not tested:** model-generated production recommendations; the evaluated flow used deterministic processing and owner-confirmed facts.
- **Not tested:** independent third-party replication.
- **Unverified/inferred only:** improved discoverability, ranking, traffic or audience growth.
- **Known limitation:** local audit evidence is persistent but not immutable.
- **Known limitation:** successful implementation does not establish comprehensive security assurance.
- **Known limitation:** universal applicability has not been established.
