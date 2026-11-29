# P18 — Implementation and validation record

[Project overview](README.md) · [Evidence](evidence.md)

## Recorded work

Performed the firewall migration at two sites and reconciled legacy networking requirements against the replacement platform.

Two-site migration is directly confirmed. Final firmware, measured interruption and complete HA/tunnel acceptance outputs are not supplied.

## Reconstructed workflow and acceptance checks

The steps below are a portfolio runbook reconstructed from the engineering method. They are not an executed checklist and do not authorize changes on real devices. Version-specific commands and exact rollback configuration must come from the approved environment plan.

1. Map zones/interfaces and classify source, destination and identity NAT before translation.
2. Reconcile rule state and ownership rather than copying every default rule.
3. Compare intended IPsec selectors and negotiated state, preserving secrets outside the repository.
4. Test LAN/WAN, DNS/DHCP and application paths at each site before decommissioning legacy gear.

## Acceptance worksheet

| Check | Expected evidence | Actual result | Disposition |
|---|---|---|---|
| Check 1 | Map zones/interfaces and classify source, destination and identity NAT before translation. | Not populated in this reconstruction | Capture before marking accepted |
| Check 2 | Reconcile rule state and ownership rather than copying every default rule. | Not populated in this reconstruction | Capture before marking accepted |
| Check 3 | Compare intended IPsec selectors and negotiated state, preserving secrets outside the repository. | Not populated in this reconstruction | Capture before marking accepted |
| Check 4 | Test LAN/WAN, DNS/DHCP and application paths at each site before decommissioning legacy gear. | Not populated in this reconstruction | Capture before marking accepted |

## Stop, rollback and handoff

Stop on unexpected scope, loss of recovery access or unexplained behavior. Preserve the last known working state and follow the approved project-specific rollback or ownership handoff. A successful configuration commit, open TCP port or assigned task is not full acceptance.

The specific outstanding evidence is: Need target configuration, final HA mode, firmware and application/VPN acceptance if publishing exact final state.

Use the [change template](../../resources/templates/CHANGE_RUNBOOK.md) to record the actual approved window, scope, responsible roles, baseline, stop conditions, restoration procedure and acceptance. Use the [incident template](../../resources/templates/INCIDENT_REVIEW.md) where diagnosis is still open.
