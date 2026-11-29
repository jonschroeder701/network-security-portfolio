# P28 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
SRC["Approved metric source - verify"] --> COL["Five-minute collection"]
COL --> DATA["Timestamped samples"]
DATA --> QA["Gap / units / reset checks"]
QA --> GRAPH["Time-series view"]
GRAPH --> SIZE["Capacity decisions"]
COL -. "Errors tracked separately" .-> ERR["Collection health"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Weekly notes describe collection setup and a two-week observation plan. The final production playbook, approved OID/API mechanism, scheduler and exported time series are not recovered in this package; ownership of the supplied work is confirmed by the author; complete collection coverage is not established.

**Topology limits:** Need final collector implementation, metric name/units, credentials design, timestamp semantics, error handling and real coverage export.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
