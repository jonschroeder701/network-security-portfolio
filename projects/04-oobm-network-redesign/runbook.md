# P04 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Owned multi-vendor architecture, migration requirements, hardware/link planning, management dependencies and procurement documentation.

By October 14, 2026 the HLD was complete, the LLD approximately half complete, quotes received and a purchase requisition/technology request submitted. Installation and production cutover are not established.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Verify every gateway/interface in scope and prevent duplicate gateway ownership during transfer.
2. Exercise firewall, core, access-uplink, Internet-switch and DCI failure cases in the approved plan.
3. Test authentication, DNS/NTP, logging, monitoring, backups and remote administrative paths.
4. Record convergence and HA session behavior against the stated thresholds; rollback on exceeded limits.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Verify every gateway/interface in scope and prevent duplicate gateway ownership during transfer. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Exercise firewall, core, access-uplink, Internet-switch and DCI failure cases in the approved plan. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Test authentication, DNS/NTP, logging, monitoring, backups and remote administrative paths. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Record convergence and HA session behavior against the stated thresholds; rollback on exceeded limits. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need final LLD, Internet handoff verification, reconciled BOM/cable schedule, procurement outcome and cutover/acceptance evidence. Simultaneous failure of both new cores at one site has no alternate management route in the accepted design.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
