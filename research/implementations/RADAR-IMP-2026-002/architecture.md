# Logical Architecture

```mermaid
flowchart TD
    H[Authenticated owner] --> D[Local owner dashboard]
    D --> K[Knowledge and recommendation store]
    R[Read-only collection and reconciliation] --> K
    K --> P[Deterministic policy and validation]
    D --> A[Exact approval record]
    A --> P
    P --> Z{Independent enforcement gateway}
    Z -->|deny| X[Recorded denial and actionable recovery]
    Z -->|authorized field and resource| W[Restricted YouTube write transport]
    W --> Y[External YouTube resource]
    Y --> V[Independent read-only verification]
    V -->|exact observed state| E[Verified execution evidence]
    V -->|stale or ambiguous| Q[Reconciliation required]
    Q --> R
    Z --> L[Protected audit and execution telemetry]
    W --> L
    V --> L
    L --> T[Execution and Trust Center views]
    T --> H
    C[Emergency write-disable] --> Z
    B[Permissions-restricted backup and recovery] --> K
    B --> L
```

**Boundary notes**

- Recommendation logic cannot approve or authorize its own output.
- The enforcement gateway checks authenticated owner, exact resource, approved fields and hash, expiry, replay, drift, payload validity and emergency-control state.
- Write and read-back are separate operations. A stale read produces a restricted state, not a retry authorization.
- The dashboard is a visibility and owner-control interface; it is not the sole enforcement mechanism.
- Local account security, Keychain, database integrity, host time and external API behavior remain trust dependencies.
- The optional local-model interface was not exercised in the evaluated production flow; recommendations and policy decisions were deterministic or owner-directed.
