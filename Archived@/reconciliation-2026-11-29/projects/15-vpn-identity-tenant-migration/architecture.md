# P15 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
C["VPN client"] --> TLS["HTTPS and pre-login"]
TLS --> P["Portal authentication"]
P <--> ID["Approved identity tenant"]
P --> G["Gateway authentication"]
G --> T["Tunnel and routes"]
T --> APP["Authorized application"]
ID -. "Deferred target synchronization" .-> NEW["Target tenant"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Encountered issues were fixed and three VPN services reverted to a working original-tenant configuration. Final migration to the target tenant remained deferred for Entra synchronization.

**Topology limits:** Need target-tenant synchronization completion, exact final approved trust settings and portal-to-business-operation acceptance. User migration totals and outage duration remain unknown.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
