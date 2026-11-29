# P41 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Disconnected old management ownership, preserved effective configuration locally, imported into the target manager, reconciled local/template boundaries and coordinated physical port/TAP cleanup.

The earlier detailed account supports cross-manager migration and reconciliation. P41 is a new index label for existing work, not a second identical migration added to P14 totals.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Capture effective local and centrally pushed configuration before disconnecting ownership.
2. Confirm correct target device group/template and intended local settings.
3. Validate push/commit, policy parity and representative flows.
4. Record physical port/TAP changes and manager cleanup as separate gates.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Capture effective local and centrally pushed configuration before disconnecting ownership. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Confirm correct target device group/template and intended local settings. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Validate push/commit, policy parity and representative flows. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Record physical port/TAP changes and manager cleanup as separate gates. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need dated physical/manager final-state comparison and acceptance for individual subphases. Avoid double-counting with P14 and P02.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
