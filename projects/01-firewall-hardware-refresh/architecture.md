# P01 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
OLD["Legacy Internet / VPN pairs"] -->|"Staged configuration and port mapping"| NEW["Replacement HA pairs"]
SW["Upstream routers and switches"] --> NEW
NEW --> APP["Internal services and VPN users"]
M["Panorama"] -. "Policy / templates" .-> NEW
OLD -. "Rollback path" .-> SW
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Both site cutovers were later reported complete. The secondary-site completion was reported on August 25, 2026, and primary-site completion on October 6. Static-ARP and physical/HA follow-up were addressed; subsequent VPN failover testing succeeded.

**Topology limits:** No measured all-site outage duration, complete final cable map, or independently captured acceptance bundle is attached. One site reported no outages; do not generalize that to an issue-free program.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
