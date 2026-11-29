# P30 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
USER["Approved remote user"] --> PORTAL["Access portal"]
PORTAL --> CTRL["Gatekeeper / control path"]
CTRL --> TARGET["Application target"]
CTRL --> MGMT["Infrastructure recovery target"]
APPROVAL["Site approval and kill switch"] -. "Controls access" .-> CTRL
CORE["Core SVI / ACL and access attachment"] --> TARGET
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Design and collaborative path analysis are supported. A final redesigned production architecture and a separate origin-dependent RDP incident lack closure.

**Topology limits:** Need final approved topology, endpoint ownership, addressing/NAT decisions, physical verification and successful origin-specific tests.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
