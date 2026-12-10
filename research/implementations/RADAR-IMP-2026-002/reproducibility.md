# Limitations and Reproducibility

## Limitations

- This is a single-owner, single-channel, local implementation study.
- Evidence was collected by the project operator and implementation tooling, not an independent auditor.
- Local SQLite records are durable but not immutable or externally notarized.
- The macOS account, Keychain, host clock and local filesystem remain trusted dependencies.
- The external API's availability, quota, normalization and read-after-write behavior remain outside application control.
- The authenticated uploads inventory may not include distributor- or Topic-managed assets.
- The final external comparison is point-in-time evidence, not continuous assurance.
- The write OAuth scope cannot itself express Tags-only authority; application enforcement supplies the narrower boundary.
- Passing tests establish behavior for tested paths and fixtures, not absence of defects.
- No claim is made that metadata changes improved discovery, ranking, traffic or engagement.
- No attempt was made to reproduce the production write operation for research publication; repeating a successful external change would be unsafe and unnecessary.

## Publication-safe reproduction protocol

An independent evaluator can reproduce the control behavior without production access:

1. Use synthetic public and private resource fixtures with no real identifiers or metadata.
2. Generate a recommendation that changes only a permitted field.
3. Verify that unresolved facts unrelated to the selected field do not block approval.
4. Bind approval to a canonical payload, selected field, synthetic resource and expiry.
5. Mutate each binding independently and confirm default-deny behavior with zero transport updates.
6. Prepare a 30-minute single-use batch and test expiry, owner mismatch, replay and concurrent submission.
7. Simulate an external service that reorders values and separately one that adds or removes a value.
8. Simulate a stale post-write read; confirm reconciliation-required state and no retry.
9. Perform a later read-only reconciliation and confirm the state transition uses recorded observation rather than reconstructed intent.
10. Verify private fixtures never enter approval or execution scope and that write-disable returns to ON.

## Evidence needed for stronger claims

- Independent audit of source, deployed binary and production evidence.
- Tamper-evident or externally anchored execution records.
- Multiple operators, channels, external services and failure modes.
- Predeclared false-allow, false-deny, latency and recovery metrics.
- Controlled or quasi-experimental analytics design before claiming audience impact.

## Integrity check

Before review, run the repository tests, inspect the diff for sensitive strings and calculate SHA-256 digests of the case-study Markdown files. Reviewers should treat changed files or hashes as a new evidence package requiring reevaluation.
