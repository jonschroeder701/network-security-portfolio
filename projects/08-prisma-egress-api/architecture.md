# P08 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
Q["Authenticated API request"] --> J["Service-category JSON"]
J --> SEL["Select active Explicit Proxy egress"]
SEL --> A["Destination allowlist proposal"]
B["Browser source observation"] --> SEL
A --> T["Destination-side retest"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** The response contained 30 active egress addresses across 15 Explicit Proxy locations. API receipt and one browser-side address verification are confirmed; destination allowlist acceptance and final service restoration are not.

**Topology limits:** Need destination-side allowlist confirmation and a successful end-to-end retest to claim final restoration. No original API-client authorship is inferred.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
