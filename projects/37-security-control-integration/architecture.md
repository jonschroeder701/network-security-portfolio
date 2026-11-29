# P37 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
SCOPE["Approved control / assessment scope"] --> RULE["Scoped network policy"]
RULE --> TOOL["Security tool dependency"]
END["Endpoint readiness"] --> TEST["Positive / negative acceptance"]
TOOL --> TEST
TEST --> OWNER["Security-owner result"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** An enterprise App-ID block-list rollout was later confirmed without reported outages. Fourteen tagged change records include additional planned/canceled/blocked validation work; they are not fourteen completed security deployments.

**Topology limits:** Need final per-control acceptance and application-owner signoff for specific records. Avoid invented attack-blocking or risk-reduction metrics.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
