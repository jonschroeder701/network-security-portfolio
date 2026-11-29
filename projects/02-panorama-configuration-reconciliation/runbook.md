# P02 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Selected the active firewall as the configuration authority, renamed/reconciled local objects, imported configuration, moved rules, merged templates, used Expedition deduplication and validated commits and pushes.

Later direct confirmation establishes successful import, reconciliation, synchronization and push with zero downtime. Local rule changes were no longer required for the migrated scope.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Capture active effective configuration and recoverable backups before editing ownership.
2. Check references across security, NAT, PBF, decryption and GlobalProtect before deleting duplicate objects.
3. Validate manager commit and intended device push separately; inspect diff and local/template ownership.
4. Confirm HA sync, rule hits and representative traffic; stop on unexpected local overrides.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Capture active effective configuration and recoverable backups before editing ownership. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Check references across security, NAT, PBF, decryption and GlobalProtect before deleting duplicate objects. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Validate manager commit and intended device push separately; inspect diff and local/template ownership. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Confirm HA sync, rule hits and representative traffic; stop on unexpected local overrides. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: The underlying exports and original command files are not attached in this update. The public workflow is reconstructed and does not certify every original object independently.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
