# Control-Validation Matrix

| RADAR control objective | Implementation mechanism | Validation method | Result | Evidence label | Limitation |
|---|---|---|---|---|---|
| Explicit authority | Separate exact recommendation approval and production authorization | Persisted-state inspection; authenticated workflow tests | Passed for final operation | VERIFIED | Local owner account is the authority boundary |
| Independent enforcement | Deterministic checks outside recommendation logic | Negative and end-to-end regression tests | Denied wrong field, resource, state, expiry, replay and invalid payload | VERIFIED | Application and store share one host |
| Least privilege | Resource-, field-, purpose- and time-bound grants | Schema/code inspection; persisted interval calculation | Tags-only; maximum 30 minutes | VERIFIED | Write OAuth scope is broader than one metadata field, so application enforcement is required |
| Approval substitution protection | Canonical proposed hash and current recommendation binding | Mutation/invalidation tests | Changed metadata required new approval | VERIFIED | SHA-256 records are not externally signed |
| Replay prevention | Atomic single-use authorization and batch state transition | Duplicate-execution tests and observed rejection | Duplicate submission produced no second update | VERIFIED | SQLite is mutable by a privileged local account |
| Fresh-state verification | Pre-execution read and protected-field drift comparison | Mock drift tests and authenticated preflight | Drift stopped execution | VERIFIED | Time exists between preflight and execution; execution rechecks |
| Payload validation | Shared YouTube tag validator | Boundary/unit tests and exact request preflight | Final payloads 363–493 characters | VERIFIED | Platform rules may change |
| Private-resource exclusion | Visibility policy before approval/batch creation | Database aggregate and tests | Three excluded; zero private approvals | VERIFIED | Future visibility changes require a fresh collection |
| Stop on ambiguity | Batch stop and reconciliation-required state | Delayed-read tests and production evidence | No blind retry | VERIFIED | External propagation timing is uncontrolled |
| Independent post-execution verification | Separate read-only transport and observed-state hash | Final external comparison | 17/17 tags; 17/17 titles and descriptions preserved | VERIFIED | Point-in-time evidence only |
| Emergency containment | Write-disable checked before use and restored after outcomes | Persisted control inspection and tests | ON at closure | VERIFIED | Privileged local tampering remains possible |
| Evidence transparency | Separate approval, authorization, execution and verification records | Database/schema and report inspection | Distinct lifecycle records present | VERIFIED | Local ledger is not immutable |
| Accountability | Owner-bound records and correlated audit events | Persisted aggregate inspection | Actions attributable within local system | VERIFIED | Browser action is not cryptographic proof of human intent |
| Safe degradation | Default deny, actionable errors, read-only recovery | Negative tests and observed failure handling | Restricted state on expiry, drift, invalid payload and stale read | VERIFIED | Availability depends on local host and Google APIs |
| Audience benefit | Future 30/60/90-day descriptive comparisons | Not yet observed | No claim | UNVERIFIED | Causal attribution requires a stronger design |
