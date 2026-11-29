# P22 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
CLIENT["Approved clients / webhook sources"] --> EDGE["Edge firewall"]
EDGE --> WAF["F5 WAF and client listener"]
WAF --> LTM["LTM / backend routing"]
LTM --> KONG["Kong gateway nodes"]
KONG --> API["Internal business APIs"]
KONG --> SAAS["SaaS and identity endpoints"]
KONG --> ERP["Separate ERP security path"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** The October update confirms go-live and testing of all three environments. Of six subsequent inbound changes, four tested successfully and two remained under investigation. Later URI-routing/webhook work is incremental scope.

**Topology limits:** Need final retests for the two inbound additions, unmatched Kong route and later webhook requests. Exact final listener/URI matches and application transactions remain useful additions.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
