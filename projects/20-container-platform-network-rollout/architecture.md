# P20 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
CLIENT["Application clients"] --> EDGE["Approved origin steering"]
EDGE --> FW["Regional firewall"]
FW --> VIP["Cluster / application VIP role"]
VIP --> WORK["Workload nodes and services"]
MGMT["ALB and management roles"] --> WORK
WORK --> DEP["Registries / identity / logging"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Network design and implementation are supported by active VLAN/SVI snapshots, with a later update reporting five regional environments exclusively on the new platform. Kubernetes/software installation and every individual requirement’s acceptance are not implied.

**Topology limits:** Need final per-region acceptance, NAT/source identity and selected platform/CNI details only if a reproducible deployment is desired.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
