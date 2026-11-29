# P04 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
I["Redundant Internet handoff"] --> F["FortiGate HA pair"]
D["Internal DCI routing"] --> F
F --> C["Nexus vPC core pair"]
C --> A["Dual-homed access pair"]
A --> T1["Management tier A"]
A --> T2["Management tier B"]
F -. "FortiManager / FortiAnalyzer" .-> M["Management services"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** By October 14, 2026 the HLD was complete, the LLD approximately half complete, quotes received and a purchase requisition/technology request submitted. Installation and production cutover are not established.

**Topology limits:** Need final LLD, Internet handoff verification, reconciled BOM/cable schedule, procurement outcome and cutover/acceptance evidence. Simultaneous failure of both new cores at one site has no alternate management route in the accepted design.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
