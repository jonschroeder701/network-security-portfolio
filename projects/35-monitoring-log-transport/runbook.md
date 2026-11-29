# P35 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Authored coordinated F5/firewall plans, investigated session/transport behavior and enabled monitoring/logging dependencies across regional and cloud environments.

27 records are tagged. An earlier UDP-session clear restored matching/forwarding; the separate October 2026 TCP 5014 loss incident remains open in P24.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Verify exact transport and service port at sender, VIP, pool and receiver.
2. Account for existing sessions when validating new policy matches.
3. Check source identity/SNAT and correlate records across each hop.
4. Separate sender loss, receiver receipt and searchable downstream delivery.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Verify exact transport and service port at sender, VIP, pool and receiver. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Account for existing sessions when validating new policy matches. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Check source identity/SNAT and correlate records across each hop. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Separate sender loss, receiver receipt and searchable downstream delivery. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need per-service transport acceptance and final X-Forwarded-For trust/consumption checks. Platform access does not establish dashboard or monitoring-software authorship.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
