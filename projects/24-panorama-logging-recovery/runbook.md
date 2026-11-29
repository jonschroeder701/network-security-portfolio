# P24 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Sized and changed VM/log storage, recovered from a failed system-disk resize, diagnosed plugin/endpoint behavior and compared sender, F5, Cribl and VM-network observations.

The final 32-vCPU/128-GB configuration with a 224-GB system disk and eight 2-TB log disks recovered healthy collection. Commercial endpoint correction restored Mobile User, Explicit Proxy and HIP logs. The October TCP forwarding-drop incident remains unresolved.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Validate storage activation, collector connection/sync/health and category-specific log search.
2. Check actual cloud-log categories independently from diagnostic command status.
3. Measure deltas with timestamp/counter-reset awareness and compare sender versus receiver over the same interval.
4. Track F5 connections/pool health, Cribl receipt and Splunk delivery separately; record the October incident as open until post-fix evidence exists.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Validate storage activation, collector connection/sync/health and category-specific log search. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Check actual cloud-log categories independently from diagnostic command status. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Measure deltas with timestamp/counter-reset awareness and compare sender versus receiver over the same interval. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Track F5 connections/pool health, Cribl receipt and Splunk delivery separately; record the October incident as open until post-fix evidence exists. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need TCP incident root cause/change/retest, final collector topology and normalized retention evidence. Dedicated collectors remain a design, not six installed devices.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
