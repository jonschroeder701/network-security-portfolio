# P17 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Designed and built the lab, created role diagrams and a reversible firewall-swap guide, documented deployment/support processes and authored the supplied Fortinet provisioning guidance.

One built lab and a delivered class are confirmed. Integration-server and WAN checks were marked verified; a guide showed successful one-device installation/synchronization. Some Wi-Fi/licensing/comparison checks remained pending.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Check each cable-role mapping before switching firewall variants.
2. Verify only the intended DHCP source and expected client addressing.
3. Test WAN, external integration, application flow and management separately.
4. Record rollback cable/power/wireless steps and the result of each exercise.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Check each cable-role mapping before switching firewall variants. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Verify only the intended DHCP source and expected client addressing. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Test WAN, external integration, application flow and management separately. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Record rollback cable/power/wireless steps and the result of each exercise. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need final DHCP ownership, remaining wireless checks and class attendance/assessment if those metrics are desired. Referenced unsupplied manuals were not read in this update.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
