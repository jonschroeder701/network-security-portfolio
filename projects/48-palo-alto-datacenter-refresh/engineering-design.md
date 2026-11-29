# Independent PA-5400-family hardware refresh — engineering design

[Project overview](README.md) · [Implementation and acceptance](engineering-runbook.md) · [CLI reference](operational-checks.cli.txt) · [Editable diagram](engineering-design.mmd)

**Artifact classification:** Reconstructed from the existing public project account. Diagram relationships and lab examples are not production exports, approved as-built drawings, or proof of execution. Where the source does not establish exact topology, values or results, the example is explicitly illustrative.

## Logical architecture

```mermaid
flowchart TD
SCOPE["Two data centers: four HA pairs total"] --> OLD["Legacy PA-3200-family devices"]
PAN["Central Panorama policy and template ownership"] --> OLD
PAN --> NEW["PA-5400-family replacement pairs"]
LOCAL["Local interface, routing and device dependencies"] --> STAGE["Reconcile replacement candidate"]
NEW --> STAGE
OOB["Management, HA and console access"] --> STAGE
STAGE --> READY["Verify configuration parity and HA readiness"]
READY --> MOVE["Coordinate approved remote-hands cable moves"]
MOVE --> TEST["Service path, sync and redundancy verification"]
TEST --> DONE["Zero downtime outcome confirmed"]
TEST -. "Unexpected behavior" .-> RESTORE["Restore approved previous path"]
```

## Scope

A distinct September 2026 project replaced four PA-3200 HA pairs (eight appliances) with PA-5400-family equipment across two data centers. Completed with zero downtime. Do not confuse this with the [PA-3440 project](../03-firewall-hardware-refresh/README.md).

## Low-level design review

| Dependency | Engineering consideration | Source limit |
| --- | --- | --- |
| Central configuration | Verify device group, template and synchronization | Exact production hierarchy unpublished |
| Local settings | Identify network/device settings outside central templates | Exact interface and routing map unpublished |
| HA | Validate management, heartbeat and peer health | Exact HA link design and pair distribution unknown |
| Physical | Stage media and approved port mapping; remote hands execute coordinated moves | Actual cable matrix unavailable here |
| Validation | Compare service and redundancy state before/after | Zero downtime confirmed; independent timing captures not supplied |

## Decision and rationale

Reconcile replacement configuration, including local dependencies, before connecting it to the serving path. Establish management and console reachability independent of service traffic. Coordinate remote-hands moves only against the approved physical map.

The diagram depicts a general migration sequence; it intentionally does not invent pair placement or routing protocols specific to this project.
