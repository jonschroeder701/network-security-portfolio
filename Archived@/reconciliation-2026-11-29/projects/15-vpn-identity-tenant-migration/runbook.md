# P15 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Diagnosed client/portal/SAML issues, compared metadata and return endpoints, corrected access dependencies and restored working authentication through a controlled three-service fallback.

Encountered issues were fixed and three VPN services reverted to a working original-tenant configuration. Final migration to the target tenant remained deferred for Entra synchronization.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Verify TLS/name trust and portal pre-login before inspecting SAML assertions.
2. Match tenant, issuer, signing trust and return/ACS endpoints; use redacted metadata only.
3. Test portal, gateway, tunnel, route and authorized application separately.
4. Validate rollback to the approved working identity configuration and preserve least privilege.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Verify TLS/name trust and portal pre-login before inspecting SAML assertions. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Match tenant, issuer, signing trust and return/ACS endpoints; use redacted metadata only. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Test portal, gateway, tunnel, route and authorized application separately. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Validate rollback to the approved working identity configuration and preserve least privilege. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need target-tenant synchronization completion, exact final approved trust settings and portal-to-business-operation acceptance. User migration totals and outage duration remain unknown.

Use the [change template](../../templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../templates/INCIDENT_REVIEW.md) where diagnosis is still open.
