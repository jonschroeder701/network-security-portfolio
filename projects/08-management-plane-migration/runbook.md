# P03 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Changed management identity/addressing and authentication; coordinated DNS/IPAM, monitoring and manager updates; corrected FortiAuthenticator dependencies and rebuilt affected F5 trust relationships.

The broader Palo Alto/F5 phase was reported completed and tested. F5 trust/HA and GUI authentication were restored. Panorama’s own address change and an older-environment phase remained separate pending work.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Verify console/local recovery access and authenticate through the intended RADIUS path.
2. Check host and tenant routes independently, including AAA source/return path.
3. Verify authoritative sync direction and active/standby state before traffic-group testing.
4. Validate DNS/IPAM, monitoring, central management and User-ID dependencies after readdressing.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Verify console/local recovery access and authenticate through the intended RADIUS path. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Check host and tenant routes independently, including AAA source/return path. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Verify authoritative sync direction and active/standby state before traffic-group testing. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Validate DNS/IPAM, monitoring, central management and User-ID dependencies after readdressing. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Individual DNS, NetBox, SolarWinds and manager completion receipts are not all present; no full disaster-recovery result is implied by management reachability.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
