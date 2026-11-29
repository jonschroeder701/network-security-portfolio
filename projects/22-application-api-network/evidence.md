# P22 — Evidence and attribution

[Project overview](README.md) · [Evidence rules](../../docs/EVIDENCE.md) · [Full change ledger](../../evidence/README.md)

## Current project-level conclusion

The October evidence snapshot confirms QA/UAT/production go-live and testing, with four of six **subsequent incremental inbound changes** tested successfully and two still under investigation at that checkpoint. The engineer later confirmed that **Agentic AP** and **BeOnPay validation** were two distinct successful projects (November 2026). Neither the 30 change ledger entries nor general WAF tests are conclusively mapped to one named application in this file; avoid transferring their counts without record-level identification.

## Source basis

- October 18, 2026 reconciled IT experience master inventory, including earlier records and dated corrections.
- October 18, 2026 service-change reconciliation and its structured ledger where tags apply.
- Detailed notes below are selected passages from those supplied summaries, not a new inspection of underlying recordings, screenshots or production exports.

Project-level confirmation can establish an outcome beyond the last notification, but does not establish the close code of every related change. A zero here means no record tagged to this project in the supplied ledger, not no work performed.

## Tagged change records (30)

| Record | Technical scope | Supported personal role |
|---|---|---|
| [SC0356](../../evidence/months/2026-06.md#sc0356) | Initial Kong API integration access in QA | Change assignee, Implementation task assignee |
| [SC0360](../../evidence/months/2026-06.md#sc0360) | Business Central development to Kong QA integration | Change assignee, Implementation task assignee |
| [SC0361](../../evidence/months/2026-06.md#sc0361) | External application to Kong QA integration | Change assignee |
| [SC0362](../../evidence/months/2026-06.md#sc0362) | External application to Kong QA integration | Change assignee |
| [SC0363](../../evidence/months/2026-06.md#sc0363) | External application to Kong QA integration | Change assignee, Implementation task assignee |
| [SC0383](../../evidence/months/2026-08.md#sc0383) | Salesforce and Azure DevOps integration access | Change assignee, Implementation task assignee |
| [SC0389](../../evidence/months/2026-08.md#sc0389) | Azure DevOps webhook HTTPS ingress across application environments | Change assignee |
| [SC0390](../../evidence/months/2026-08.md#sc0390) | Azure DevOps webhook HTTPS ingress across application environments | Change assignee |
| [SC0391](../../evidence/months/2026-08.md#sc0391) | Azure DevOps webhook HTTPS ingress across application environments | Change assignee |
| [SC0392](../../evidence/months/2026-08.md#sc0392) | Kong UAT cross-data-center ingress correction | Change assignee, Implementation task assignee |
| [SC0399](../../evidence/months/2026-09.md#sc0399) | Kong UAT outbound Business Central and SAP integration | Change assignee, Implementation task assignee |
| [SC0401](../../evidence/months/2026-09.md#sc0401) | Kong UAT outbound Business Central and SAP integration | Change assignee, Implementation task assignee |
| [SC0402](../../evidence/months/2026-09.md#sc0402) | Production Kong access based on the UAT pattern | Change assignee, Implementation task assignee |
| [SC0403](../../evidence/months/2026-09.md#sc0403) | Production Kong outbound Business Central and SAP access | Change assignee, Implementation task assignee |
| [SC0406](../../evidence/months/2026-09.md#sc0406) | Business Central QA access to the Kong UAT virtual service | Change assignee, Implementation task assignee |
| [SC0408](../../evidence/months/2026-09.md#sc0408) | Business Central QA access to the Kong UAT virtual service | Change assignee, Implementation task assignee |
| [SC0409](../../evidence/months/2026-09.md#sc0409) | Business Central production access to Kong production VIP | Change assignee, Implementation task assignee |
| [SC0411](../../evidence/months/2026-09.md#sc0411) | Kong VIP listener versus backend-port investigation | Change assignee, Implementation task assignee |
| [SC0412](../../evidence/months/2026-09.md#sc0412) | Bidirectional Business Central and Kong QA integration | Implementation task assignee |
| [SC0414](../../evidence/months/2026-09.md#sc0414) | Bidirectional Business Central QA and Kong UAT integration | Implementation task assignee |
| [SC0415](../../evidence/months/2026-09.md#sc0415) | Bidirectional Business Central and Kong production integration | Implementation task assignee |
| [SC0416](../../evidence/months/2026-09.md#sc0416) | Kong outbound SaaS workflow integration | Change assignee, Implementation task assignee |
| [SC0417](../../evidence/months/2026-09.md#sc0417) | Kong outbound SaaS workflow integration | Change assignee, Implementation task assignee |
| [SC0420](../../evidence/months/2026-09.md#sc0420) | Kong business-system integration port update | Implementation task assignee |
| [SC0421](../../evidence/months/2026-09.md#sc0421) | Production Kong SAP egress at two data centers | Implementation task assignee |
| [SC0426](../../evidence/months/2026-10.md#sc0426) | Atlassian sandbox ingress to Kong QA | Change assignee, Implementation task assignee |
| [SC0427](../../evidence/months/2026-10.md#sc0427) | Dynatrace egress from Kong UAT and production | Change assignee, Implementation task assignee |
| [SC0428](../../evidence/months/2026-10.md#sc0428) | Dynatrace egress from Kong UAT and production | Change assignee, Implementation task assignee |
| [SC0436](../../evidence/months/2026-10.md#sc0436) | Planned QA ingress from Azure DevOps or Jira | Change assignee, Implementation task assignee |
| [SC0437](../../evidence/months/2026-10.md#sc0437) | Planned QA ingress from Azure DevOps or Jira | Change assignee, Implementation task assignee |

## What would improve this case

Need final retests for the two inbound additions, unmatched Kong route and later webhook requests. Exact final listener/URI matches and application transactions remain useful additions.

## Attribution boundary

Personally implemented networking for production, QA and UAT; managed environment-specific traffic requirements, WAF troubleshooting, certificates/allowlists and application-owner acceptance. No unrelated team work, instructor demonstration, connected-platform administration or newly generated example is represented as historical personal authorship.

## Hardware, software and date source audit

The [October 21 source register](../../docs/VERSION_DATE_REGISTER.md) preserves model/revision/build evidence, filename and document dates, configuration clocks and source coverage. Runtime, boot targets, legacy template versions and proposed hardware remain distinct.

## Named-project attribution

[Agentic AP / BeOnPay overview](../44-application-delivery/README.md). Both projects were successful, but the historical service-change ledger retains workstream-based tags rather than an independent, complete application-to-change crosswalk. Successful project outcomes and unfinished incremental requests are compatible; keep separate result units and dates.
