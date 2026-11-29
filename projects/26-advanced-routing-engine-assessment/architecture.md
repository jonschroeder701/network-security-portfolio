# P26 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
INV["Routing inventory"] --> LAB["Policy equivalence and lab checks"]
LAB --> SHIFT["Traffic-shift readiness"]
SHIFT --> SITE["First-site migration gate"]
SITE --> VALID["Routing / application validation"]
VALID --> NEXT["Next site / estate"]
VALID -. "Failed gate" .-> BACK["Rollback"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Architecture evaluation and phased planning are supported. No completed production conversion or measured routing benefit is established.

**Topology limits:** Need chosen software/device compatibility, route-policy equivalence, lab results, approved rollback and actual cutover evidence.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
