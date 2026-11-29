# P21 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
HOST["Four database / application hosts"] --> DATA["Database VLAN and SVI"]
HOST --> ISCSI["Storage access VLAN - L2"]
HOST --> MIRROR["Storage mirror VLAN - L2"]
ILO["Host management ports"] --> MGMT["Management VLAN and SVI"]
DATA --> CORE["Existing switch stack / uplinks"]
MGMT --> CORE
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Personal architecture/deployment is confirmed. Later snapshots show the four VLAN roles active and database/management SVIs up/up at three captured sites; storage replication and failover acceptance are not supplied.

**Topology limits:** Need storage software/replication health, host teaming, failure tests and complete security-path evidence for stronger storage availability claims.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
