# P35 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
SEND["Telemetry sender"] --> POLICY["Source-to-VIP policy"]
POLICY --> VIP["F5 virtual service"]
VIP --> POOL["Worker pool"]
POOL --> STORE["Logging / monitoring destination"]
ID["Source identity / SNAT / transport"] -. "Validate both sides" .-> VIP
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** 27 records are tagged. An earlier UDP-session clear restored matching/forwarding; the separate October 2026 TCP 5014 loss incident remains open in P24.

**Topology limits:** Need per-service transport acceptance and final X-Forwarded-For trust/consumption checks. Platform access does not establish dashboard or monitoring-software authorship.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
