# P15 — Evidence and attribution

[Project overview](README.md) · [Evidence rules](../../docs/EVIDENCE.md) · [Full change ledger](../../evidence/README.md)

## Current project-level conclusion

Encountered issues were fixed and three VPN services reverted to a working original-tenant configuration. Final migration to the target tenant remained deferred for Entra synchronization.

## Source basis

- October 18, 2026 reconciled IT experience master inventory, including earlier records and dated corrections.
- October 18, 2026 service-change reconciliation and its structured ledger where tags apply.
- Detailed notes below are selected passages from those supplied summaries, not a new inspection of underlying recordings, screenshots or production exports.

Project-level confirmation can establish an outcome beyond the last notification, but does not establish the close code of every related change. A zero here means no record tagged to this project in the supplied ledger, not no work performed.

## Tagged change records (5)

| Record | Technical scope | Supported personal role |
|---|---|---|
| [SC0015](../../evidence/months/2024-12.md#sc0015) | Prisma SAML URL correction in Azure | Change creator |
| [SC0016](../../evidence/months/2024-12.md#sc0016) | Intermittent SAML failure when switching Prisma gateways | Change creator |
| [SC0280](../../evidence/months/2026-03.md#sc0280) | Backup VPN authentication migration between Azure tenants | Change creator |
| [SC0317](../../evidence/months/2026-04.md#sc0317) | Primary VPN SAML tenant update | Change creator |
| [SC0379](../../evidence/months/2026-07.md#sc0379) | Staged removal of legacy GlobalProtect SAML configuration | Change assignee, Change creator, Implementation task assignee |

## What would improve this case

Need target-tenant synchronization completion, exact final approved trust settings and portal-to-business-operation acceptance. User migration totals and outage duration remain unknown.

## Attribution boundary

Diagnosed client/portal/SAML issues, compared metadata and return endpoints, corrected access dependencies and restored working authentication through a controlled three-service fallback. No unrelated team work, instructor demonstration, connected-platform administration or newly generated example is represented as historical personal authorship.

## Hardware, software and date source audit

The [October 21 source register](../../docs/VERSION_DATE_REGISTER.md) preserves model/revision/build evidence, filename and document dates, configuration clocks and source coverage. Runtime, boot targets, legacy template versions and proposed hardware remain distinct.
