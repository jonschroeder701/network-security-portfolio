# P36 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Handled SAML and certificate changes, User-ID/domain-controller requirements, AAA routing, role-permission diagnosis and staged removal of unused authentication objects.

34 tagged records preserve specific work. An August 3, 2026 personal note confirms deletion of two unused authentication profiles, an IdP profile and metadata certificate after reference checks; deferred tenant migration remains separate.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Verify each certificate/metadata object’s consumers before replacement or deletion.
2. Test portal/gateway/administrative paths and role privileges separately.
3. Check source and return routes to AAA plus directory/DNS reachability.
4. Retain reference checks and scope rollback for privilege/authentication changes.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Verify each certificate/metadata object’s consumers before replacement or deletion. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Test portal/gateway/administrative paths and role privileges separately. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Check source and return routes to AAA plus directory/DNS reachability. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Retain reference checks and scope rollback for privilege/authentication changes. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need final role matrices, certificate trust checks and ownership-confirmed renewal/rotation evidence for specific requests.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
