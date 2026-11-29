# P24 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
S["Strata Logging Service"] --> P["Panorama collection"]
D["Data-center firewalls"] --> P
P -->|"TCP 5014"| F["F5 virtual service"]
F --> W1["Cribl worker A"]
F --> W2["Cribl worker B"]
F -. "Healthy third member" .-> W3["Cribl worker C"]
W1 --> L["Splunk"]
W2 --> L
W3 --> L
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** The final 32-vCPU/128-GB configuration with a 224-GB system disk and eight 2-TB log disks recovered healthy collection. Commercial endpoint correction restored Mobile User, Explicit Proxy and HIP logs. The October TCP forwarding-drop incident remains unresolved.

**Topology limits:** Need TCP incident root cause/change/retest, final collector topology and normalized retention evidence. Dedicated collectors remain a design, not six installed devices.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
