# P22 — Listener And Backend

Client listener port, URI routing, pool/backend port and downstream application access are separate checkpoints. The September note about backend 8443 does not prove a client-facing 8443 listener existed.

```mermaid
flowchart TD
CLIENT["Approved webhook or API client"] --> DNS["Public service name"]
DNS --> VIP["F5 client-facing HTTPS listener"]
VIP --> WAF["Request and URI evaluation"]
WAF --> KONG["Kong backend listener"]
KONG --> BC["Business-system API"]
KONG --> CLOUD["SaaS workflow endpoint"]
REQ["Application URI-match requirement"] -. "Required before routing change" .-> WAF
```

## Viewable diagram

![listener and backend diagram](listener-and-backend.svg)

[Editable Graphviz source](listener-and-backend.dot) · [Mermaid source](listener-and-backend.mmd)
