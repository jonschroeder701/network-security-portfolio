# P14 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
LOCAL["Effective configuration"] --> EXP["Expedition reconciliation"]
EXP --> DEF["Definitions and groups"]
DEF --> RULE["Profiles and rulebases"]
RULE --> SCOPE["Shared and all device groups"]
SCOPE --> VALID["Preview / commit / push"]
VALID --> REVIEW["Traffic-guided rule review"]
REVIEW -. "Recurring governance" .-> EXP
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Cleanup completion is directly confirmed. Approximately 2,000 rules were reviewed, about half edited and about 200 unused rules disabled. Weekly four-hour sessions describe cadence; total hours are unknown.

**Topology limits:** Sanitized original command transcriptions are now included; dated execution/validation output remains useful. No measured labor savings or security-effectiveness percentage is available.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
