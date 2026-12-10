# RADAR in Practice: Governed Production Operations and Cross-Domain Validation Through the KrispyMemphis Catalog Manager

Research ID: `RADAR-IMP-2026-002`

## Executive summary

The KrispyMemphis Catalog Manager was used to test whether a single-owner, local application could separate recommendation generation from authority to change production metadata. The completed implementation managed a 20-asset catalog, excluded three private assets from public optimization, and applied approved Tags-only changes to all 17 public assets. A final read-only comparison observed exact tag conformance for 17 of 17 public assets while the 17 titles and 17 descriptions remained equal to their protected baselines. The application test suite passed 135 tests, emergency write-disable was ON at closure, and a permissions-restricted final backup was present.

These results are evidence for this implementation and observation time only. They do not establish improved discoverability, audience growth, universal YouTube consistency or independent validation of RADAR. The implementation also exposed material defects in usability, authorization lifecycle handling, metadata validation and post-write observation. The defects and their corrections are part of the result, not excluded from it.

## Research objective

Evaluate whether the RADAR separation of evidence, authorization and execution can govern a real external metadata operation while preserving explicit owner control, exact resource and field scope, independent enforcement, replay resistance, protected fields and inspectable evidence.

The study asked RADAR's three questions separately:

1. **What does the system know?** Read-only catalog and analytics evidence, owner-confirmed knowledge, current metadata and deterministic validation results.
2. **What is it permitted to do?** Only the exact owner-approved fields for exact public resources, within expiring single-use authorizations.
3. **What actually happened?** Persisted execution events plus independent read-only comparison of intended and observed metadata.

## System boundary

The implementation was a local macOS application bound to loopback. It used separate read-only and write-capable OAuth paths, local SQLite stores, a deterministic recommendation and validation layer, an authenticated owner dashboard, a governed execution service, and read-only post-execution verification. The macOS account, Keychain, local databases, host clock, Google APIs and the authenticated owner remained inside or adjacent to the trust boundary.

The tested production operation was intentionally narrow: Tags-only changes to public catalog assets. Titles, descriptions and unrelated metadata were protected. Private assets were ineligible. Approval, production authorization, execution and verification were separate persisted states.

### AI-capable and deterministic components

The recommendation architecture included an optional interface for local model inference, but no suitable local model was available during the evaluated workflow. The final catalog recommendations, validation, approval decisions, authorization checks, production execution and verification were deterministic or owner-directed. This study does **not** claim that AI inference was exercised in the production operation. The owner supplied artistic facts and approval; deterministic code enforced format, scope and lifecycle policy.

The Artist Knowledge Base stored owner-confirmed facts with provenance. The recommendation engine combined that knowledge with read-only metadata and deterministic rules. Separate credentials supported read-only evidence collection and the narrowly mediated write path. Backup and recovery preserved databases, safe connection status and knowledge records while intentionally excluding OAuth material.

## RADAR governance mapping

The implementation reflected the following RADAR v1.0 principles:

- **Explicit authority:** consequential operations required authenticated owner approval of canonical metadata followed by a separate production authorization.
- **Independent enforcement:** deterministic application controls—not a language model—checked fields, resource binding, expiry, approval hashes, drift, replay and emergency disable state.
- **Least privilege:** authorizations were limited by resource, selected field, purpose and time; write access was unavailable outside an execution window.
- **Evidence transparency:** owner-confirmed knowledge, API observations, deterministic results and unresolved information were distinguished; this study uses RADAR's VERIFIED, SOURCE-REPORTED, INFERRED and UNVERIFIED labels.
- **Continuous verification:** current metadata was re-read before execution; drift or changed approved values required reevaluation; post-state was read independently.
- **Accountability:** approvals, authorizations, executions, policy decisions and reconciliation were correlated to an authenticated owner and recorded executor path.
- **Safe degradation:** validation failure, drift, expiry, stale visibility or ambiguous verification stopped the operation; the system did not silently broaden authority or blindly retry.

Live metadata updates were treated as RADAR A3 operations: material external changes requiring explicit qualified human approval. Read-only collection and reconciliation were bounded A1 operations. The risk labels describe the implementation's policy use; they are not a certification.

## Operating sequence

1. Collect current catalog state through an authorized read-only path.
2. Generate deterministic recommendations while preserving original metadata and evidence provenance.
3. Present exact field-level differences to the authenticated owner.
4. Bind approval to canonical metadata, resource, fields and recommendation version.
5. Create a separate, single-use production authorization with a maximum 30-minute validity, bounded by the approval's remaining validity.
6. Re-read current metadata and deny on drift, invalid payload, wrong resource, stale approval or overlapping authority.
7. Execute at most one update per authorized resource and stop the batch on ambiguity or failure.
8. Independently read the external state; record verified, failed or reconciliation-required status.
9. Use read-only reconciliation for delayed visibility without repeating an ambiguous write.
10. Restore emergency write-disable to ON after every outcome.

## Verified outcomes

| Outcome | Evidence classification | Result |
|---|---|---:|
| Catalog assets collected | VERIFIED | 20 |
| Public assets in governed optimization scope | VERIFIED | 17 |
| Private assets excluded | VERIFIED | 3 |
| Public tag payloads matching approved values | VERIFIED | 17/17 |
| Public titles preserved | VERIFIED | 17/17 |
| Public descriptions preserved | VERIFIED | 17/17 |
| Private-resource approval records | VERIFIED | 0 |
| Regression tests | VERIFIED | 135 passed, 0 failures |
| Emergency write-disable at closure | VERIFIED | ON |
| Final backup | VERIFIED | present; directory mode 700 and file mode 600 |
| Improved discovery or engagement | UNVERIFIED | no causal claim |

The final descriptive analytics window ended before completion of the catalog operation. It is a future comparison baseline, not evidence of metadata impact.

## Defects and corrective learning

| Defect or failure | Observed effect | Correction | Final evidence |
|---|---|---|---|
| Unrelated requirements blocked a Tags-only approval | Missing songwriting, production or classification facts could deny an operation that did not change those fields | Approval eligibility was scoped to exact selected fields and any facts on which those fields depended | Regression tests and 17 current Tags-only approvals |
| Approval workflow created excessive friction | Cross-page corrections, manual resource identification and opaque denials increased owner effort | Inline resource-bound confirmation, automatic reevaluation and actionable denial guidance | Browser acceptance observations and HTTP regressions |
| Renewed batch authority could overlap stale unexecuted authority | Multiple still-valid paths could create operational ambiguity | Renewal includes only never-attempted resources and revokes their superseded authorizations; attempted/verified resources are excluded | Batch-lineage tests and persisted renewal evidence |
| Authorization rejection was ambiguous and validity was impractical | Fresh owner actions could appear expired, used or session-mismatched without identifying the condition | Maximum validity became 30 minutes, bounded by approval expiry; the UI shows expiry/remaining time and records exact denial conditions | Authenticated loopback test and persisted 30-minute batch intervals |
| YouTube reordered tags | Ordered comparison could report a false mismatch despite equivalent tag sets | Verification compares normalized exact tag membership while still rejecting added, removed or duplicate values | Reordering and delayed-reconciliation regression tests |
| External reads lagged writes | Immediate verification sometimes returned prior metadata | The executor recorded reconciliation required, stopped, restored disable, and allowed later read-only reconciliation without retrying the update | Persisted reconciliation events and final external reads |
| Tag counting was inconsistent | Earlier recommendation validation omitted quotation overhead for tags containing spaces; an oversized payload reached production validation | One shared validator now applies separators and quotation overhead across recommendation, UI, simulation, preflight and live request construction | Unit tests, live-equivalent preflight and final 363–493 character payloads |
| Invalid payload rejection happened too late in the workflow | The first oversized set was denied before transport update but after owner preparation and authorization | Authenticated, non-mutating pre-submit preflight now constructs the exact request and rejects invalid values before batch preparation | Preflight regressions; zero update calls on invalid fixtures |
| Initial end-to-end validation was inadequate | Component tests did not expose the combined browser, lifecycle, external-normalization and delayed-read behaviors before owner acceptance | Later gates added authenticated browser-path tests with mocked write transport, complete mocked batches, live-equivalent preflight and independent production reads | 135-test suite plus final read-only catalog verification |

No correction weakened CSRF enforcement, exact approval binding, replay prevention, drift detection, private-asset exclusion or explicit owner authorization.

The [chronological implementation findings](implementation-findings.md) record observed behavior, root cause, operational and governance impact, corrective action, verification and remaining limitations for each material issue.

## Cross-domain findings

The case supports five bounded implementation findings:

1. **Authorization evidence is not execution evidence.** Approval and authorization proved intent and scope; only persisted execution plus external observation supported an outcome claim.
2. **Equivalent external representations require semantic comparison.** Exact governance does not always mean byte-order equality; normalization rules must be field-specific and deterministic.
3. **Eventual consistency is an authorization problem when retries have side effects.** A stale read cannot safely authorize a repeated write. Read-only reconciliation preserves both safety and evidence integrity.
4. **Usability defects can become governance defects.** Opaque denials and redundant steps encourage workarounds. Clear, resource-bound next actions reduced friction while retaining enforcement.
5. **Shared validation is a control, not only a code-quality choice.** Divergent counting rules allowed an invalid payload to survive too far into the governed workflow.

## Conclusion

The implementation demonstrated a bounded form of governed production operation: exact owner-approved Tags-only changes reached 17 public assets, protected fields remained unchanged, private assets remained outside execution, ambiguous observations failed closed, and final state was independently re-read. It also demonstrated that governance quality depends on operational details—normalization, expiration, supersession, browser behavior, external consistency and actionable feedback—not merely the presence of an approval button.

The result is a case study, not a framework validation claim. Generalization requires independent implementations, larger and more diverse operations, stronger audit immutability, measured false-allow/false-deny rates and externally reviewed evidence.

Universal applicability has not been established, independent third-party replication has not occurred, live rollback has not been demonstrated, and successful completion does not establish comprehensive security assurance.
