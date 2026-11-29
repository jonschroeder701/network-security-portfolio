# P28 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Worked with a colleague on five-minute measurements for two Panorama environments, API/Ansible troubleshooting, alternative SNMP discovery and Grafana review.

Weekly notes describe collection setup and a two-week observation plan. The final production playbook, approved OID/API mechanism, scheduler and exported time series are not recovered in this package; ownership of the supplied work is confirmed by the author; complete collection coverage is not established.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Validate timestamp timezone, cadence and metric units before graphing.
2. Distinguish a gauge from a cumulative counter; never derive rates across resets.
3. Report gaps/duplicates and the observed window instead of assuming complete collection.
4. Compare the collected metric with the approved source mechanism and a contemporaneous CLI observation.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Validate timestamp timezone, cadence and metric units before graphing. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Distinguish a gauge from a cumulative counter; never derive rates across resets. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Report gaps/duplicates and the observed window instead of assuming complete collection. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Compare the collected metric with the approved source mechanism and a contemporaneous CLI observation. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need final collector implementation, metric name/units, credentials design, timestamp semantics, error handling and real coverage export.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
