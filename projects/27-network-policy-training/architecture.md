# P27 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
REQ["Traffic requirement"] --> FLOW["Path and device-group selection"]
FLOW --> POLICY["Objects / App-ID / profiles"]
POLICY --> REVIEW["Peer review and preview"]
REVIEW --> PUSH["Scoped commit / push"]
PUSH --> TEST["Session / log / application checks"]
TEST -. "Explain findings" .-> LEARN["Knowledge transfer"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** The October 10, 2025 recording is approximately 83 minutes 28 seconds. Delivery to two technical groups is supported; attendee count, assessments and measured productivity gains are not.

**Topology limits:** Need permission-cleared original teaching material, transcript and optional feedback if publishing the actual class. The supplied inventory summarizes previously sampled recordings; they were not rewatched here.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
