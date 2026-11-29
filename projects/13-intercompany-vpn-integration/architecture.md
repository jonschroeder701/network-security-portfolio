# P13 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
REMOTE["Partner routing domain"] --> VPN["Temporary IPsec peers"]
VPN --> CORE["Local core / DCI"]
CORE --> RED["Scoped redistribution"]
RED --> BR["Branch paths"]
CORE -. "Later phase" .-> NEW["Direct hosted-workload interconnect"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Temporary tunnels and some connectivity worked. The route-distribution gap and phased delivery plan were identified; not all downstream postchecks or later interconnect phases are recorded.

**Topology limits:** Need agreed peer parameters, negotiated-state outputs, per-prefix downstream postchecks and completion of later interconnect phases. Omit original peers and keys.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
