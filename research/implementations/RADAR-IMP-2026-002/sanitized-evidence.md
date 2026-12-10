# Sanitized Evidence Record

Evidence date: December 10, 2026

This record is derived from local Git state, aggregate read-only database queries, filesystem permission inspection, the executed regression suite and the final independent metadata comparison. Identifiers and payloads are intentionally omitted.

| Evidence item | Sanitized observation | Method |
|---|---|---|
| Application baseline | `7f598da` | Git HEAD inspection |
| Catalog collection | 20 assets: 17 public, 3 private | Latest completed collection aggregate |
| Current public approvals | 17 distinct public resources | Approval/visibility aggregate |
| Private approvals | 0 | Approval/visibility aggregate |
| Verified production resources | 17 distinct public resources | Execution/authorization/visibility aggregate |
| Historical verified production executions | 20 records across 17 resources | Execution-state aggregate; includes earlier pilots and later exact versions |
| Final tag observation | 17/17 equal to active approved payloads | Separate read-only external comparison |
| Protected title observation | 17/17 equal to protected baselines | Separate read-only external comparison |
| Protected description observation | 17/17 equal to protected baselines | Separate read-only external comparison |
| Regression suite | 135 tests passed in 18.991 seconds | `unittest` discovery with loopback access |
| Emergency control | write-disable = 1 (ON) | Execution-control aggregate |
| Batch validity | persisted intervals approximately 30 minutes | Batch timestamps aggregate |
| Final backup | present; directory 700, files 600 | Filesystem inventory and mode inspection |
| Git working tree at evidence collection | clean | Git status inspection |

## Failure evidence retained in aggregate

- Two production-batch denial audit records were present.
- Stopped batches and renewal events were preserved rather than overwritten.
- Reconciliation-required events were preserved separately from verified outcomes.
- One failed production execution record remained in history.
- Consumed/invalid authority was not reused to manufacture a success record.

Counts support lifecycle analysis but do not disclose resource identifiers, metadata values, authentication material or raw logs.

## Test qualification

An initial sandboxed rerun could not bind loopback ports and produced 25 environment-permission errors. The identical suite was rerun with loopback access and passed all 135 tests. The failed sandbox run is not represented as an application regression.
