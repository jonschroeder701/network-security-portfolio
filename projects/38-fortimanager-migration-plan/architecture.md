# P38 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
OLD["Old FortiManager"] --> BACK["Backup and ownership inventory"]
BACK --> REMOVE["Controlled old-manager removal"]
REMOVE --> NEW["New-manager registration"]
NEW --> MAP["Policy / template mapping"]
MAP --> CHECK["Install preview and per-site checks"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Planning and assigned responsibility are supported by SC0193. Assignment alone does not establish that all five migrations executed or completed.

**Topology limits:** Need actual execution dates, old/new versions, per-site synchronization and connectivity acceptance.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
