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
ID -. "Required group sync completed" .-> NEW["Target tenant"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current outcome:** After an interim three-VPN fallback, the same migration ultimately completed when the infrastructure team synchronized IGT Entra groups with Everi Active Directory (engineer-confirmed November 2026). The dashed dependency represents the now-resolved group synchronization prerequisite, not a still-deferred project.

**Topology limits:** The diagram depicts logical layers, not the precise production tenant trust, a count of every enrolled user, or independently measured end-to-end migration downtime. Exact per-VPN acceptance evidence has not been published.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
