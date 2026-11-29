# P23 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
FM["FortiGate controller"] --> FL["FortiLink"]
FL --> SW["Managed FortiSwitch"]
SW --> A["Application endpoint"]
SW --> B["Test equipment"]
FM --> UP["Upstream / cloud security path"]
A -. "Application tests" .-> UP
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Two lab contexts are directly confirmed. Later reports include installed gear, resolved routing/upstream blocks and an endpoint-configuration correction.

**Topology limits:** Need final sanitized lab port/VLAN matrix and acceptance outputs to make exact rebuilding instructions.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
