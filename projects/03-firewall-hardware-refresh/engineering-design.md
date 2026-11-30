# PA-3440 two-data-center refresh — engineering design

[Project overview](README.md) · [Implementation and acceptance](engineering-runbook.md) · [CLI reference](operational-checks.cli.txt) · [Editable diagram](engineering-design.mmd)

**Artifact classification:** Reconstructed from the existing public project account. Diagram relationships and lab examples are not production exports, approved as-built drawings, or proof of execution. Where the source does not establish exact topology, values or results, the example is explicitly illustrative.

## Logical architecture

```mermaid
flowchart TD
UP["Upstream routing and switching"] --> LEG["Legacy HA pair: serving current traffic"]
LEG --> SVC["Internet or VPN service path"]
PAN["Panorama: existing policy and templates"] --> LEG
PAN --> NEW["Staged replacement HA pair"]
OOB["Independent management and console access"] --> NEW
NEW --> PRE["Precheck: port mapping, link monitor, configuration parity"]
PRE --> GATE["Confirm known working service path"]
GATE --> MOVE["Move approved connections with one serving path preserved"]
MOVE --> TEST["HA, LACP, routes, ARP, VPN and application checks"]
TEST --> ACCEPT["Accept pair before next pair or site"]
TEST -. "Critical failure: isolate replacement" .-> ROLL["Restore original path and retest"]
ROLL --> LEG
```

## Scope and constraints

Eight PA-3440 appliances replaced six PA-5220 and two PA-3250 appliances across two data centers. The engineer confirmed zero downtime; follow-up ARP and VPN failover work was also recorded. This is distinct from the separate PA-5400-family refresh.

The diagram describes the **per-pair migration pattern**, not a verified port-level map or allocation of pairs to sites. Actual interface numbers, addresses and cabling are excluded.

## Low-level engineering worksheet

| Domain | Baseline and replacement comparison | Failure risk |
| --- | --- | --- |
| Physical | Media, speed, optics, port mapping and switch partner | Incorrect link type or disabled port |
| Aggregate Ethernet | Member assignment, LACP partner and expected bundle state | Partial bundle or inconsistent hashing |
| HA | Peer status, link state, election, sync and monitoring references | Dual-active behavior, unexpected failover |
| Routing | Virtual router, static route and BGP/OSPF adjacency | Route withdrawal or asymmetric return |
| VPN | IKE/IPsec SAs, protected prefixes, client tunnel and routing | Established tunnel with broken application flow |
| Central management | Panorama connectivity, template/device-group assignment and effective policy | Local dependency lost during push |
| Layer 2 / NAT | Upstream ARP, static ARP dependencies, next-hop and translated identity | Stale neighbor or wrong return path |

## Architecture decision record

Stage one pair at a time rather than making concurrent irreversible moves; retain a known serving path and independent console access. Port remapping and HA-link-monitor dependencies are treated as first-class constraints, not just configuration copying. The observed ARP correction and later successful VPN failover are documented in the [technical notes](technical-notes.md).
