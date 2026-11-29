# P33 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
REQ["Application owner requirements"] --> FLOW["Source / destination / service intent"]
FLOW --> ON["On-premises enforcement"]
FLOW --> CLOUD["Cloud / SaaS dependencies"]
ON --> NET["Network validation"]
CLOUD --> NET
NET --> APP["Application-owner acceptance"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** The ledger contains 126 tagged records with varied status. Explicit examples include a PostgreSQL policy implementation on August 12, 2026 and a ServiceNow API App-ID addition; other requests are planned, canceled or awaiting acceptance.

**Topology limits:** Per-record close notes and application acceptance remain missing for many requests. This thematic group is not one formally named 126-change project.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
