# P34 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
FAIL["Observed failure"] --> DNS["DNS and request correctness"]
DNS --> PATH["Forward / return path"]
PATH --> POLICY["Policy and security inspection"]
POLICY --> TCP["Listener / TCP / TLS"]
TCP --> APP["Authentication / business operation"]
APP --> OUT["Scoped outcome or owner handoff"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** 59 records are tagged to this workstream. Examples include successful return-path correction, partial DPA testing and an AKS flow whose network closure did not establish overall application success.

**Topology limits:** Need per-incident root-cause/change/retest chains for open registry, RDP, multimedia, route-restoration and other requests.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
