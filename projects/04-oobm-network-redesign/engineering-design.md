# Two-site OOBM design and migration — engineering design

[Project overview](README.md) · [Implementation and acceptance](engineering-runbook.md) · [CLI reference](operational-checks.cli.txt) · [Editable diagram](engineering-design.mmd)

**Artifact classification:** Reconstructed from the existing public project account. Diagram relationships and lab examples are not production exports, approved as-built drawings, or proof of execution. Where the source does not establish exact topology, values or results, the example is explicitly illustrative.

## Logical architecture

```mermaid
flowchart TD
INET["Existing provider and Internet router roles"] --> ISW["Redundant Internet handoff switches"]
ISW --> FA["FortiGate HA member A"]
ISW --> FB["FortiGate HA member B"]
FA <-->|"Two HA heartbeat paths required"| FB
FA -->|"Inside LACP intent"| NA["New Nexus vPC peer A"]
FA --> NB["New Nexus vPC peer B"]
FB --> NA
FB --> NB
NA <-->|"Peer link and keepalive are separate roles"| NB
NA --> ACCESS["Existing dual-homed management access"]
NB --> ACCESS
ACCESS --> T1["Management tier A"]
ACCESS --> T2["Management tier B"]
NA -->|"Layer 2 routing transit"| DCI["DCI SVI and OSPF boundary"]
NB --> DCI
DCI --> CORP["Internal enterprise and inter-site path"]
FA -. "Central policy and log services" .-> FM["FortiManager and FortiAnalyzer"]
FB -. "Central policy and log services" .-> FM
```

## Design status

HLD completed; LLD and procurement in progress in the published October snapshot. The documented design selects two FortiGate 201G and two Nexus N9K-C93180YC-FX3 appliances per site, with existing dual-homed management access. No installation or production cutover is claimed.

The diagram is a **single-site logical pattern repeated independently at the other site**; port/channel identifiers and precise physical wiring are illustrative, not the approved cable schedule.

## LLD decision matrix

| Domain | Supported design intent | Required final engineering review |
| --- | --- | --- |
| Gateway ownership | Transfer existing management gateways from legacy Palo Alto to FortiGate without renumbering | No simultaneous duplicate ownership; ARP convergence |
| Management tiers | Separate VLAN sets, no stretched management VLANs between sites | Allowed VLAN lists, actual port assignments and ACLs |
| Inside attachment | LACP toward redundant Nexus vPC cores; L2 transit for internal routing | Matching VLANs, vPC consistency, LACP settings and MTU |
| Corporate path | OSPF area 0 intent via DCI SVI peers; no internal BGP in stated design | Transit addressing, authentication, prefix policy, timers and metrics |
| Internet | Static default toward existing upstream router roles | Internet-side aggregation and handoff details |
| Management plane | FortiManager/FortiAnalyzer, local-in restrictions, logging and authentication dependencies | Approved source networks, emergency access and policy verification |
| HA and physical resilience | One HA pair/site, dual heartbeat paths, separate power feeds | Interface monitoring, peer keepalive, optics, power and failure tests |

## Illustrative logical addressing (not production)

| Segment | Example | Role |
| --- | --- | --- |
| Tier A | 10.60.10.0/24 | FortiGate-owned management gateway |
| Tier B | 10.60.20.0/24 | Separate policy and gateway |
| OSPF transit | 10.60.30.0/29 | FortiGate to DCI via L2 core |
| Peer keepalive | Separate dedicated reachability | Must not depend on the vPC peer link |

These are independent lab values. Never infer the real VLAN numbers, routing metric, interface or peer addresses from them.

## Architecture trade-offs

Separating management gateway ownership reduces dependence on the data firewall path but creates an explicit OOBM-core dependency. The source records the accepted limitation that failure of both new cores at one site leaves no alternate management path. Do not claim that a single-node redundancy test proves recovery from that dual-core failure.

The source calls for site-by-site migration, both tiers together, preserving gateway addresses. The 15-minute management-access target, 30-minute rollback threshold and one-minute route-convergence target are **planned criteria**, not measured results. See [source drawing review](source-design-review.md) and [detailed technical notes](technical-notes.md).
