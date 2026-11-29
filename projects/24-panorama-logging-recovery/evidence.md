# P24 — Evidence and attribution

[Project overview](README.md) · [Evidence rules](../../docs/EVIDENCE.md) · [Full change ledger](../../evidence/README.md)

## Current project-level conclusion

The final 32-vCPU/128-GB configuration with a 224-GB system disk and eight 2-TB log disks recovered healthy collection. Commercial endpoint correction restored Mobile User, Explicit Proxy and HIP logs. The October TCP forwarding-drop incident remains unresolved.

## Source basis

- October 18, 2026 reconciled IT experience master inventory, including earlier records and dated corrections.
- October 18, 2026 service-change reconciliation and its structured ledger where tags apply.
- Detailed notes below are selected passages from those supplied summaries, not a new inspection of underlying recordings, screenshots or production exports.

Project-level confirmation can establish an outcome beyond the last notification, but does not establish the close code of every related change. A zero here means no record tagged to this project in the supplied ledger, not no work performed.

## Tagged change records (3)

| Record | Technical scope | Supported personal role |
|---|---|---|
| [SC0108](../../evidence/months/2025-05.md#sc0108) | Panorama restart and disk cleanup | Change creator |
| [SC0434](../../evidence/months/2026-10.md#sc0434) | Cloud Services plugin diagnostic downgrade | Change creator, Implementation task assignee |
| [SC0439](../../evidence/months/2026-10.md#sc0439) | Planned detailed-versus-summary log-quota adjustment | Change creator, Implementation task assignee |

## What would improve this case

Need TCP incident root cause/change/retest, final collector topology and normalized retention evidence. Dedicated collectors remain a design, not six installed devices.

## Attribution boundary

Sized and changed VM/log storage, recovered from a failed system-disk resize, diagnosed plugin/endpoint behavior and compared sender, F5, Cribl and VM-network observations. No unrelated team work, instructor demonstration, connected-platform administration or newly generated example is represented as historical personal authorship.

## Hardware, software and date source audit

The [October 21 source register](../../docs/VERSION_DATE_REGISTER.md) preserves model/revision/build evidence, filename and document dates, configuration clocks and source coverage. Runtime, boot targets, legacy template versions and proposed hardware remain distinct.
