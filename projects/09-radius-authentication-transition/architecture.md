# P09 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
LOGIN["Administrative login"] --> SEQ["Authentication sequence"]
SEQ --> NEW["New RADIUS profile"]
NEW --> OK["Authorized role"]
SEQ -. "Configured continuation conditions" .-> OLD["Prior RADIUS profile"]
OLD --> OK
LOCAL["Local recovery access"] -. "Independent verification" .-> OK
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** The migration/fallback configuration was tested successfully. The evidence does not enumerate every rejection, timeout or server-failure case.

**Topology limits:** Need a failure-mode matrix with actual timeout, rejection and recovery results to claim universal fallback behavior.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
