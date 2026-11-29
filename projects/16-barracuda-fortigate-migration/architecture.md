# P16 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
LEG["Legacy policy / NAT / routing"] --> REVIEW["Use and dependency review"]
REVIEW --> VAR["Site metavariables and policy package"]
TPL["Ordered provisioning templates"] --> VAR
VAR --> FG["FortiGate HA pair"]
FG --> CORE["Existing Cisco core"]
FG --> VPN["Two underlays / four overlays"]
CORE --> APP["Regional applications"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Personal policy migration and hardening are confirmed. Later snapshots show replacement ports connected and successful specific routing repairs. Exact full-fleet acceptance, downtime and every unresolved worksheet requirement are not established.

**Topology limits:** Need final per-site acceptance, normalized policy/NAT mapping, AAA/logging confirmation and year/completion meaning for undated target dates.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
