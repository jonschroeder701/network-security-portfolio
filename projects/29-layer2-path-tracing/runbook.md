# P29 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Correlated two endpoint ARP/MAC entries, followed port-channel and trunk paths through Nexus switching and identified ESXi uplink context.

The September 16, 2025 notes establish systematic evidence collection. Final cause, corrective change and successful closure are not recorded.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Correlate IP to MAC and verify the observation time.
2. Follow the MAC hop by hop and check effective VLAN membership on every link.
3. Distinguish static host aggregation from upstream LACP and record bundle/member state.
4. Compare host uplink behavior with switch evidence before selecting a remediation.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Correlate IP to MAC and verify the observation time. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Follow the MAC hop by hop and check effective VLAN membership on every link. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Distinguish static host aggregation from upstream LACP and record bundle/member state. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Compare host uplink behavior with switch evidence before selecting a remediation. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need endpoint capture/counters, host teaming state and incident conclusion. This is separate from the later resolved OSPF MTU incident.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
