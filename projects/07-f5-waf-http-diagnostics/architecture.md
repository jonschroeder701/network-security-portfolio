# P07 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
REQ["Client request"] --> WAF["F5 WAF validation"]
WAF -->|"Malformed query"| BLOCK["Rejection and support ID"]
WAF -->|"Corrected encoding"| APP["Application gateway"]
BLOCK --> LOG["Request log correlation"]
LOG --> OWNER["Application correction"]
OWNER --> REQ
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** A malformed request containing an unencoded space produced a Bad HTTP version violation. Application-side URL reformatting/encoding resolved the case. Logging attachment was personally performed; application code authorship is not claimed.

**Topology limits:** No measured MTTR, transaction volume, attack-prevention rate or final long-term logging-retention result is established.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
