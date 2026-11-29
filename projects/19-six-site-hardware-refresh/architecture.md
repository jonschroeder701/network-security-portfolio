# P19 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
STAGE["Rack and configure"] --> SHIP["Ship mapped equipment"]
SHIP --> SITE["Site cutover readiness"]
SITE --> CORE["Uplink / routing verification"]
CORE --> DOWN["Controlled downstream reconnection"]
DOWN --> NOC["NOC and application checks"]
SITE -. "Remote hands / console / power" .-> SUPPORT["Recovery dependencies"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Personal six-site delivery is directly confirmed. One captured cutover ended with the downstream network reconnected, no SolarWinds nodes down and a healthy application-floor observation; this is not an all-site zero-downtime metric.

**Topology limits:** Need dated per-site acceptance and complete final model/software inventory for an exact six-site implementation register.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
