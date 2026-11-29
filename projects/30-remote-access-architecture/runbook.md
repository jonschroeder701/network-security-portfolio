# P30 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Gathered requirements, reviewed core/access configuration, coordinated security/systems/field-services input and examined approval, NAT and kill-switch dependencies.

Design and collaborative path analysis are supported. A final redesigned production architecture and a separate origin-dependent RDP incident lack closure.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Verify effective interface mode and endpoint attachment with field services.
2. Map portal/control/target addresses and source identity at each hop.
3. Test permitted and blocked origins plus kill-switch behavior under approved conditions.
4. Verify systems recovery access separately from application access.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Verify effective interface mode and endpoint attachment with field services. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Map portal/control/target addresses and source identity at each hop. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Test permitted and blocked origins plus kill-switch behavior under approved conditions. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Verify systems recovery access separately from application access. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need final approved topology, endpoint ownership, addressing/NAT decisions, physical verification and successful origin-specific tests.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
