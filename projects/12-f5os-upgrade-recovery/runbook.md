# P12 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Performed host upgrade work, kept tenants stopped during host upgrade, engaged F5 support for rollback, corrected a Remote GID conflict, retried successfully and replaced incompatible optics onsite.

Later evidence confirms vendor-assisted recovery/rollback, successful retry and F5 optic replacement restoring links and tenants. This supersedes the earlier unresolved-upgrade snapshot.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Verify counterpart service and recoverable host/tenant backups before maintenance.
2. Check host boot state, local and remote AAA, tenant state, links and pool/application health independently.
3. Confirm supported optics and link/aggregate state against the actual hardware context.
4. Test intended HA state and representative applications after retry.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Verify counterpart service and recoverable host/tenant backups before maintenance. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Check host boot state, local and remote AAA, tenant state, links and pool/application health independently. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Confirm supported optics and link/aggregate state against the actual hardware context. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Test intended HA state and representative applications after retry. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need final per-host software/tenant/HA outputs and exact acceptance scope. No definitive universal platform-service root cause is supplied.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
