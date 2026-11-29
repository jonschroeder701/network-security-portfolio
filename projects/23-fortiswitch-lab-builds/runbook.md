# P23 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Configured and installed FortiSwitches with FortiGates, applied training, prepared missing equipment dependencies and worked with colleagues on upstream/cloud reachability.

Two lab contexts are directly confirmed. Later reports include installed gear, resolved routing/upstream blocks and an endpoint-configuration correction.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Verify managed-switch authorization and FortiLink synchronization.
2. Check access/native/allowed VLAN behavior on each intended port.
3. Test endpoint addressing before assuming a firewall fault.
4. Confirm upstream policy and cloud return path using the actual application.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Verify managed-switch authorization and FortiLink synchronization. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Check access/native/allowed VLAN behavior on each intended port. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Test endpoint addressing before assuming a firewall fault. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Confirm upstream policy and cloud return path using the actual application. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need final sanitized lab port/VLAN matrix and acceptance outputs to make exact rebuilding instructions.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
