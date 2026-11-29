# P18 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
S1["Legacy site A"] --> MAP["Zone / NAT / VPN reconciliation"]
S2["Legacy site B"] --> MAP
MAP --> F1["Replacement site A"]
MAP --> F2["Replacement site B"]
F1 --> TEST["Per-site acceptance"]
F2 --> TEST
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Two-site migration is directly confirmed. Final firmware, measured interruption and complete HA/tunnel acceptance outputs are not supplied.

**Topology limits:** Need target configuration, final HA mode, firmware and application/VPN acceptance if publishing exact final state.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
