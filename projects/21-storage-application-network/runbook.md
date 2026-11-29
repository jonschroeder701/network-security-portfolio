# P21 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Designed and deployed network segmentation, VLANs, SVIs, host access ports and existing-uplink extensions for the StorMagic/application initiative.

Personal architecture/deployment is confirmed. Later snapshots show the four VLAN roles active and database/management SVIs up/up at three captured sites; storage replication and failover acceptance are not supplied.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Verify four VLAN roles and the two intended routed SVIs.
2. Confirm access-port roles and existing trunk allowed lists; distinguish configured membership from link-up state.
3. Have systems/storage owners validate host attachment, replication and witness behavior.
4. Record negative segmentation checks and application acceptance without inventing storage performance.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Verify four VLAN roles and the two intended routed SVIs. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Confirm access-port roles and existing trunk allowed lists; distinguish configured membership from link-up state. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Have systems/storage owners validate host attachment, replication and witness behavior. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Record negative segmentation checks and application acceptance without inventing storage performance. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need storage software/replication health, host teaming, failure tests and complete security-path evidence for stronger storage availability claims.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
