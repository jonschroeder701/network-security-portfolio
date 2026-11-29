# P34 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Used traffic/session logs, App-ID/service matching, traceroute, DNS checks, connectivity probes and user-assisted application tests across multiple platforms.

59 records are tagged to this workstream. Examples include successful return-path correction, partial DPA testing and an AKS flow whose network closure did not establish overall application success.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Confirm exact test source, destination, port, timestamp and expected application action.
2. Trace forward and return paths and correlate policy plus inspection logs.
3. Check listener, TLS, authentication and business response separately from TCP success.
4. Close only the validated scope and name any handoff to a different owner.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Confirm exact test source, destination, port, timestamp and expected application action. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Trace forward and return paths and correlate policy plus inspection logs. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Check listener, TLS, authentication and business response separately from TCP success. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Close only the validated scope and name any handoff to a different owner. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need per-incident root-cause/change/retest chains for open registry, RDP, multimedia, route-restoration and other requests.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
