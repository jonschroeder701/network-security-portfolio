# P35 — Evidence and attribution

[Project overview](README.md) · [Evidence rules](../../docs/EVIDENCE.md) · [Full change ledger](../../evidence/README.md)

## Current project-level conclusion

27 records are tagged. An earlier UDP-session clear restored matching/forwarding; the separate October 2026 TCP 5014 loss incident remains open in P24.

## Source basis

- October 18, 2026 reconciled IT experience master inventory, including earlier records and dated corrections.
- October 18, 2026 service-change reconciliation and its structured ledger where tags apply.
- Detailed notes below are selected passages from those supplied summaries, not a new inspection of underlying recordings, screenshots or production exports.

Project-level confirmation can establish an outcome beyond the last notification, but does not establish the close code of every related change. A zero here means no record tagged to this project in the supplied ledger, not no work performed.

## Tagged change records (27)

| Record | Technical scope | Supported personal role |
|---|---|---|
| [SC0038](../../evidence/months/2025-02.md#sc0038) | Azure AKS logging access to Loggly | Change assignee |
| [SC0044](../../evidence/months/2025-03.md#sc0044) | Azure AKS logging access to Loggly | Change assignee |
| [SC0053](../../evidence/months/2025-03.md#sc0053) | Azure AKS logging access to Loggly | Change assignee |
| [SC0065](../../evidence/months/2025-04.md#sc0065) | FortiAnalyzer syslog through a Barracuda hub | Change creator |
| [SC0121](../../evidence/months/2025-06.md#sc0121) | Monitoring access to three Azure Kubernetes endpoints | Change assignee, Implementation task assignee |
| [SC0122](../../evidence/months/2025-06.md#sc0122) | Monitoring access to nine Azure Cassandra nodes | Change assignee, Implementation task assignee |
| [SC0130](../../evidence/months/2025-07.md#sc0130) | F5 and Panorama integration for a Cribl ingest service | Change assignee, Implementation task assignee |
| [SC0131](../../evidence/months/2025-07.md#sc0131) | Cribl cloud-leader access across two virtual systems | Change assignee, Implementation task assignee |
| [SC0137](../../evidence/months/2025-07.md#sc0137) | Monitoring proxy HTTPS destination update | Change creator |
| [SC0141](../../evidence/months/2025-07.md#sc0141) | Correct Cribl ingest transport from TCP to UDP | Change assignee, Implementation task assignee |
| [SC0143](../../evidence/months/2025-07.md#sc0143) | Enterprise Cribl leader and distribution access | Implementation task assignee |
| [SC0144](../../evidence/months/2025-07.md#sc0144) | SolarWinds DPA SQL monitoring across on-premises and Azure | Change assignee, Implementation task assignee |
| [SC0167](../../evidence/months/2025-08.md#sc0167) | Five-site Loggly access update | Change creator |
| [SC0175](../../evidence/months/2025-09.md#sc0175) | Wavefront-to-Grafana monitoring network integration | Change assignee, Implementation task assignee |
| [SC0203](../../evidence/months/2025-11.md#sc0203) | Fluentd-to-Elasticsearch connectivity | Change assignee, Implementation task assignee |
| [SC0230](../../evidence/months/2025-12.md#sc0230) | Cross-cluster Prometheus observability connectivity | Change assignee, Implementation task assignee |
| [SC0255](../../evidence/months/2026-01.md#sc0255) | Cribl-to-Wiz security-alerting connectivity | Change assignee, Implementation task assignee |
| [SC0263](../../evidence/months/2026-01.md#sc0263) | Grafana access to application servers | Change assignee |
| [SC0273](../../evidence/months/2026-02.md#sc0273) | F5 WAF routing for alternate-data-center validation | Change assignee, Implementation task assignee |
| [SC0294](../../evidence/months/2026-03.md#sc0294) | Database Performance Analyzer access for a SQL availability group | Change assignee, Implementation task assignee |
| [SC0307](../../evidence/months/2026-04.md#sc0307) | Logging-profile coverage and pre-rule/post-rule organization | Change creator |
| [SC0308](../../evidence/months/2026-04.md#sc0308) | F5 X-Forwarded-For insertion | Change assignee, Change creator, Implementation task assignee |
| [SC0313](../../evidence/months/2026-04.md#sc0313) | Logging-profile coverage and pre-rule/post-rule organization | Change creator |
| [SC0393](../../evidence/months/2026-08.md#sc0393) | SolarWinds access to regional cloud SQL servers | Change assignee, Implementation task assignee |
| [SC0411](../../evidence/months/2026-09.md#sc0411) | Kong VIP listener versus backend-port investigation | Change assignee, Implementation task assignee |
| [SC0427](../../evidence/months/2026-10.md#sc0427) | Dynatrace egress from Kong UAT and production | Change assignee, Implementation task assignee |
| [SC0428](../../evidence/months/2026-10.md#sc0428) | Dynatrace egress from Kong UAT and production | Change assignee, Implementation task assignee |

## What would improve this case

Need per-service transport acceptance and final X-Forwarded-For trust/consumption checks. Platform access does not establish dashboard or monitoring-software authorship.

## Attribution boundary

Authored coordinated F5/firewall plans, investigated session/transport behavior and enabled monitoring/logging dependencies across regional and cloud environments. No unrelated team work, instructor demonstration, connected-platform administration or newly generated example is represented as historical personal authorship.

## Hardware, software and date source audit

The [October 21 source register](../../docs/VERSION_DATE_REGISTER.md) preserves model/revision/build evidence, filename and document dates, configuration clocks and source coverage. Runtime, boot targets, legacy template versions and proposed hardware remain distinct.
