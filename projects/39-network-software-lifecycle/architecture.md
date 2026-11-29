# P39 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
DRIVER["Vulnerability / reliability / compatibility"] --> PLAN["Version and dependency review"]
PLAN --> SEQ["HA / inactive-site sequence"]
SEQ --> CHANGE["Approved maintenance"]
CHANGE --> VERIFY["Runtime / content / traffic checks"]
VERIFY --> REG["Final device register"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Nineteen tagged records preserve requested releases and responsibility. Only later explicit outcomes establish completion; P31 and P12 contain stronger completion evidence for their specific work.

**Topology limits:** Need actual start/end, final per-device inventory, HA/application validation and canceled/replacement request relationships.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
