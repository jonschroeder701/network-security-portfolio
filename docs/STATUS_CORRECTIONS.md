# Corrections incorporated in this revision

The October 18 inventory supersedes earlier unresolved checkpoints where it provides an explicit later outcome. The new project IDs follow P01–P41 in that inventory, not the former folder numbering.

| Earlier limitation | Reconciled current statement |
|---|---|
| Hardware series broadly described; cutovers pending | Latest workbook identifies eight PA-3440 targets; both site cutovers and later failover confirmed |
| Local-to-Panorama import only | Reconciliation, merge/deduplication and push completed with zero downtime reported |
| F5 management/HA unresolved | Management phase tested; trust/HA and administrative authentication restored |
| Browser and RDP planning only | Core browser/proxy stack and scoped RDP implemented/tested; later cleanup remains |
| FortiManager Central NAT mismatch unresolved | Compatible policy blocks recreated successfully |
| GENEVE only evaluated | Later transition completion reported; no performance gain invented |
| F5OS rollback/retry missing | Vendor rollback, corrected role conflict, successful retry and optic recovery confirmed |
| OOBM design deliverable status unclear | HLD complete, LLD approximately half complete, requisition submitted; no cutover evidence |
| Logging one broad unresolved issue | Capacity and endpoint recovery completed; October TCP forwarding loss separately open |
| Syslog queue truncated; two workers assumed | Queue 16,344 → 16,384; three healthy pool workers, two observed connections to two workers |
| Application networking acceptance unclear | QA/UAT/production go-live confirmed; two later inbound additions remained under investigation |
| All WAF signatures staged | Later export has 2,392 of the same 7,651 IDs out of staging; no blanket personal attribution |
| DLP participation only requested | October 15 onboarding attendance reported; rollout still unverified |
| Spare inventory/order conflated | Both data-center inventories complete; separate spare-stock order and lab work remain open |

The October 21 quota change and October 19/20 change-title dates remain planned as of the source review. No passage treats the passage of time as proof of execution.

## Engineer-confirmed project clarifications — November 2026

| Project | Corrected status and scope |
| --- | --- |
| Firewall refreshes | **Two separate projects**, both completed with zero downtime: P01 replaced six PA-5220 and two PA-3250 with eight PA-3440 devices; the distinct earlier case documents a PA-3200-to-PA-5400-family refresh. |
| P15 VPN identity | One multi-phase migration, completed once IGT Entra synchronized necessary groups with Everi Active Directory. Earlier three-service fallback and four-service cutover reflect different phases, not seven independent VPN migrations. |
| Policy cleanup | The approximately 2,000-rule P14 script-focused effort is **inside** the broader approximately 10,000-rule review program. |
| Application delivery | Agentic AP and BeOnPay validation are **separate successful IGT projects**; technical details must be attributed to their actual case. |

These are author-confirmed outcome updates, not newly recovered production exports. See [project crosswalk](CONSOLIDATION_PLAN.md).
