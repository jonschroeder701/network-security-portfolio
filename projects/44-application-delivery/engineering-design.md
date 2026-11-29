# AI application delivery and separate validation engagement — engineering design

[Project overview](README.md) · [Implementation and acceptance](engineering-runbook.md) · [CLI reference](operational-checks.cli.txt) · [Editable diagram](engineering-design.mmd)

**Artifact classification:** Reconstructed from the existing public project account. Diagram relationships and lab examples are not production exports, approved as-built drawings, or proof of execution. Where the source does not establish exact topology, values or results, the example is explicitly illustrative.

## Logical architecture

```mermaid
flowchart TD
CLIENT["Authorized application client"] --> DNS["DNS record and virtual service selection"]
DNS --> EDGE["Approved firewall and routing path"]
EDGE --> VIP["F5 virtual listener"]
VIP --> TLS["TLS and application security policy"]
TLS --> WAF["Advanced WAF request inspection"]
WAF --> LTM["LTM pool and health monitoring"]
LTM --> A["Application service path at site A"]
LTM --> B["Redundant application service path at site B"]
A --> DEP["Approved backend dependencies"]
B --> DEP
WAF -. "Request correlation" .-> OBS["Network and application owner validation"]
LTM -. "Pool health and response correlation" .-> OBS
DEP --> OBS
```

## Agentic AP: architectural case

The successful production launch required DNS, firewall policy, routing, F5 Advanced WAF and LTM, and redundancy across two data centers. I led network/security integration; application owners retained application code and business acceptance responsibility.

The diagram is a **logical reconstructed service path**, not an as-built topology. Exact VIP placement, TLS termination, persistence, monitor values and inter-site failover mechanics have not been published. Two-site redundancy does not imply an independently demonstrated active/active load-balancing design.

## Synthetic service contract

| Layer | Example intent | Review requirement |
| --- | --- | --- |
| DNS | app.example.net resolves to a lab VIP | TTL, intended listener and rollback record |
| Listener | 192.0.2.10, HTTPS | Certificate identity and client trust |
| Pool | Fictional application nodes | Approved backend port and health URI |
| WAF | Enforce expected URL/method/request contract | Scope exceptions to validated application behavior |
| Firewall | Approved client and backend paths | Explicit source/destination/service and return route |
| Redundancy | Alternate site path | Approved failover procedure and functional test |

## BeOnPay: separate validation case

Successful validation is author-confirmed. The available public narrative does not establish its exact topology, test count, configurations, or whether it uses the same F5 deployment. Do not transfer the Agentic AP design, metrics or WAF incidents into this case. The [validation worksheet](engineering-runbook.md) includes a separate evidence placeholder for this engagement.

For the general WAF diagnostic pattern, see the [F5 case](../45-application-delivery-waf/README.md).
