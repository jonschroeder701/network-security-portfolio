# P01 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Prepared replacement configuration and device inventories, reconciled local versus Panorama ownership, planned physical cutover gates, participated in cutovers and resolved post-cutover dependencies.

Both site cutovers were later reported complete. The secondary-site completion was reported on August 25, 2026, and primary-site completion on October 6. Static-ARP and physical/HA follow-up were addressed; subsequent VPN failover testing succeeded.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Before cutover: compare local and pushed policy, zones, NAT, routes, HA, link-monitor references and console access.
2. At each pair: verify active path, aggregate/link state, BGP/OSPF, tunnels, sessions and representative applications before advancing.
3. After cutover: verify upstream ARP/NAT reachability and intentional active/standby behavior.
4. Rollback gate: isolate the new production path, restore the original attachment and verify the original pair before proceeding.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Before cutover: compare local and pushed policy, zones, NAT, routes, HA, link-monitor references and console access. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | At each pair: verify active path, aggregate/link state, BGP/OSPF, tunnels, sessions and representative applications before advancing. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | After cutover: verify upstream ARP/NAT reachability and intentional active/standby behavior. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Rollback gate: isolate the new production path, restore the original attachment and verify the original pair before proceeding. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

Still missing: an independently captured timing record, complete final cable map and full acceptance bundle. The engineer separately confirmed that both data-center cutovers completed with **zero downtime** in November 2026.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
