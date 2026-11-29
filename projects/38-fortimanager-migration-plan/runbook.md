# P38 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Created the change and received the implementation task, with a detailed sequence for backup, compatibility, registration, import and validation.

Planning and assigned responsibility are supported by SC0193. Assignment alone does not establish that all five migrations executed or completed.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Capture recoverable device/manager backups and compatibility evidence.
2. Verify removal of old ownership and correct discovery/registration on the new manager.
3. Review imported policy/package/template mapping before install.
4. Check sync, logs, management and representative traffic for every site.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Capture recoverable device/manager backups and compatibility evidence. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Verify removal of old ownership and correct discovery/registration on the new manager. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Review imported policy/package/template mapping before install. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Check sync, logs, management and representative traffic for every site. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need actual execution dates, old/new versions, per-site synchronization and connectivity acceptance.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
