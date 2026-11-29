# P01 — Evidence and attribution

[Project overview](README.md) · [Evidence rules](../../docs/EVIDENCE.md) · [Full change ledger](../../evidence/README.md)

## Current project-level conclusion

Both PA-3440 site cutovers completed with **zero downtime (engineer-confirmed November 2026)**. The secondary-site completion was reported on August 25, 2026, and primary-site completion on October 6. Static-ARP and physical/HA follow-up were addressed; subsequent VPN failover testing succeeded. The other PA-5400-family refresh was a separate project.

## Source basis

- October 18, 2026 reconciled IT experience master inventory, including earlier records and dated corrections.
- October 18, 2026 service-change reconciliation and its structured ledger where tags apply.
- Detailed notes below are selected passages from those supplied summaries, not a new inspection of underlying recordings, screenshots or production exports.

Project-level confirmation can establish an outcome beyond the last notification, but does not establish the close code of every related change. A zero here means no record tagged to this project in the supplied ledger, not no work performed.

## Tagged change records (5)

| Record | Technical scope | Supported personal role |
|---|---|---|
| [SC0370](../../evidence/months/2026-07.md#sc0370) | Rack-and-stack for data-center firewall refresh | Change creator |
| [SC0387](../../evidence/months/2026-08.md#sc0387) | Second-site Internet/VPN firewall hardware cutover | Change creator |
| [SC0388](../../evidence/months/2026-08.md#sc0388) | First-site Internet/VPN firewall hardware cutover | Change creator |
| [SC0429](../../evidence/months/2026-10.md#sc0429) | Deferred post-refresh VPN HA failover | Change creator |
| [SC0430](../../evidence/months/2026-10.md#sc0430) | Retirement of four old Internet/VPN firewalls | Change creator |

## What would improve this case

No independent per-cutover stopwatch evidence, full cable map or complete captured acceptance bundle is attached. The engineer confirmed zero downtime; post-cutover HA/ARP follow-up remains part of the history and is not proof of an outage.

## Attribution boundary

Prepared replacement configuration and device inventories, reconciled local versus Panorama ownership, planned physical cutover gates, participated in cutovers and resolved post-cutover dependencies. No unrelated team work, instructor demonstration, connected-platform administration or newly generated example is represented as historical personal authorship.

## Hardware, software and date source audit

The [October 21 source register](../../docs/VERSION_DATE_REGISTER.md) preserves model/revision/build evidence, filename and document dates, configuration clocks and source coverage. Runtime, boot targets, legacy template versions and proposed hardware remain distinct.
