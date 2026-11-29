# P31 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Personally completed the later five-site emergency upgrades. An earlier maintenance episode had colleague execution with personal change/validation support and is kept separate.

The latest update reports five sites completed. FortiOS 7.4.12 to 7.4.13 is the discussed path; per-device final version/HA output is not attached.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Confirm approved image/upgrade path and recovery access for the actual platform.
2. Capture HA and application baselines per site.
3. Validate version, HA synchronization, routing/tunnels and management after each site.
4. Record interruption and exceptions instead of substituting a planned estimate.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Confirm approved image/upgrade path and recovery access for the actual platform. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Capture HA and application baselines per site. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Validate version, HA synchronization, routing/tunnels and management after each site. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Record interruption and exceptions instead of substituting a planned estimate. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need per-site final versions, HA health, representative application checks and any actual interruption measurement.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
