# P16 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Assessed legacy rules, tightened any/any access, redeployed retained policy using FortiManager metavariables, authored staged plans and personally staged/verified Cisco connections at initial sites.

Personal policy migration and hardening are confirmed. Later snapshots show replacement ports connected and successful specific routing repairs. Exact full-fleet acceptance, downtime and every unresolved worksheet requirement are not established.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Review legacy use and owner requirements before translating rules.
2. Stage interface/variable references and validate exact WAN/LAN port/aggregate relationships.
3. Preserve source-NAT/public-origin identity through the approved routing change.
4. Validate partner integration, central services, HA and application paths before retiring the legacy device.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Review legacy use and owner requirements before translating rules. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Stage interface/variable references and validate exact WAN/LAN port/aggregate relationships. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Preserve source-NAT/public-origin identity through the approved routing change. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Validate partner integration, central services, HA and application paths before retiring the legacy device. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need final per-site acceptance, normalized policy/NAT mapping, AAA/logging confirmation and year/completion meaning for undated target dates.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
