# P32 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
COUNT["Physical count by site"] --> ID["Part / vendor / revision verification"]
ID --> QTY["On-hand / reserved / incoming"]
TARGET["Approved target by SKU or family"] --> GAP["Conditional deficit calculation"]
QTY --> GAP
GAP --> ORDER["Separate order approval"]
ORDER --> REC["Receipt and reconciliation"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Both data-center inventories were reported complete by October 14. Lab inventory and requested needs were incomplete; the separate strategic-spares order was not confirmed approved, placed or received.

**Topology limits:** Need lab completion, confirmed part labels, approved target policy and actual order/receipt reconciliation. No savings or repair-time reduction is measured.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
