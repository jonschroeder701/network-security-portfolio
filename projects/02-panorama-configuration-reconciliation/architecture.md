# P02 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
L["Active local configuration"] --> C["Scope and reference reconciliation"]
M["Existing Panorama objects"] --> C
C --> E["Ordered merge and deduplication"]
E --> V["Commit / push validation"]
V --> H["Managed HA pair"]
H -. "Traffic and sync evidence" .-> V
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Later direct confirmation establishes successful import, reconciliation, synchronization and push with zero downtime. Local rule changes were no longer required for the migrated scope.

**Topology limits:** The underlying exports and original command files are not attached in this update. The public workflow is reconstructed and does not certify every original object independently.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
