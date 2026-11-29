# P03 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
IP["Management address changes"] --> DEP["DNS / IPAM / monitoring / managers"]
IP --> AAA["AAA route and attributes"]
IP --> HA["F5 trust and failover references"]
AAA --> ACCESS["SSH and GUI validation"]
HA --> SYNC["Directed sync and HA validation"]
DEP --> ACCESS
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** The broader Palo Alto/F5 phase was reported completed and tested. F5 trust/HA and GUI authentication were restored. Panorama’s own address change and an older-environment phase remained separate pending work.

**Topology limits:** Individual DNS, NetBox, SolarWinds and manager completion receipts are not all present; no full disaster-recovery result is implied by management reachability.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
