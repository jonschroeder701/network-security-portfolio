# P29 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
IP["Endpoint IP-to-MAC correlation"] --> CORE["Core forwarding entry"]
CORE --> AGG["Aggregation uplink"]
AGG --> TOR["Top-of-rack host bundle"]
TOR --> HOST["ESXi uplink / VM"]
VLAN["VLAN and effective trunk membership"] -. "Cross-check each hop" .-> AGG
VLAN -. "Cross-check host attachment" .-> TOR
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** The September 16, 2025 notes establish systematic evidence collection. Final cause, corrective change and successful closure are not recorded.

**Topology limits:** Need endpoint capture/counters, host teaming state and incident conclusion. This is separate from the later resolved OSPF MTU incident.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
