# P06 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Configured remote connections/entitlements, Explicit Proxy and Mobile User policy, on-premises firewall access and routing; coordinated cloud-specific target paths.

Implementation and successful testing are directly confirmed. Later scope describes approximately 50 users, 40 destinations and four contractor groups; earlier 25, 46 and more-than-50 target snapshots describe evolving scopes and are not additive.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Test one permitted user/target and one denied user/target in each group.
2. Verify routing and return path before interpreting an RDP login failure.
3. Record session timeout, reconnect behavior and target authentication separately.
4. Confirm that newly added targets do not widen access for unrelated groups.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Test one permitted user/target and one denied user/target in each group. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Verify routing and return path before interpreting an RDP login failure. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Record session timeout, reconnect behavior and target authentication separately. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Confirm that newly added targets do not widen access for unrelated groups. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: The final deduplicated user/target matrix and session-control acceptance outputs are not supplied. Earlier and later scope counts cannot be forced into one exact population.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
