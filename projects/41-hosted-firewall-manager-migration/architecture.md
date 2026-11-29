# P41 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
OLD["Old Panorama and effective firewall state"] --> LOCAL["Preserved local configuration"]
LOCAL --> TARGET["Target Panorama import"]
TARGET --> MERGE["Scope / template / object reconciliation"]
MERGE --> PUSH["Validated managed configuration"]
PHY["Physical port and TAP migration"] --> CHECK["Service-path acceptance"]
PUSH --> CHECK
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** The earlier detailed account supports cross-manager migration and reconciliation. P41 is a new index label for existing work, not a second identical migration added to P14 totals.

**Topology limits:** Need dated physical/manager final-state comparison and acceptance for individual subphases. Avoid double-counting with P14 and P02.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
