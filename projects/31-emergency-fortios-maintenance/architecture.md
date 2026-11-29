# P31 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
APP["Approved urgent maintenance"] --> BASE["Site baseline and backup"]
BASE --> UP["Controlled device sequence"]
UP --> HA["Version / HA / route checks"]
HA --> TEST["Application and monitoring checks"]
TEST --> NEXT["Next site and final register"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** The latest update reports five sites completed. FortiOS 7.4.12 to 7.4.13 is the discussed path; per-device final version/HA output is not attached.

**Topology limits:** Need per-site final versions, HA health, representative application checks and any actual interruption measurement.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
