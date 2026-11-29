# P06 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
G["Contractor group"] --> E["SCM remote-connection entitlement"]
E --> P["Proxy / Mobile User policy"]
P --> R["Service connection and return route"]
R --> F["On-premises policy"]
F --> H["Approved RDP target"]
G -. "Denied other targets" .-> X["Negative access test"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Implementation and successful testing are directly confirmed. Later scope describes approximately 50 users, 40 destinations and four contractor groups; earlier 25, 46 and more-than-50 target snapshots describe evolving scopes and are not additive.

**Topology limits:** The final deduplicated user/target matrix and session-control acceptance outputs are not supplied. Earlier and later scope counts cannot be forced into one exact population.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
