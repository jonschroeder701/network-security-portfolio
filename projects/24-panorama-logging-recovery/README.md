# P24 — Panorama capacity, cloud-log recovery and forwarding diagnostics

**Status as of October 18, 2026:** Expansion/recovery completed; TCP loss investigation open.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Increase retained logs, recover cloud-log visibility and investigate losses between collection and downstream search.

## My contribution

Sized and changed VM/log storage, recovered from a failed system-disk resize, diagnosed plugin/endpoint behavior and compared sender, F5, Cribl and VM-network observations.

## Supported outcome

The final 32-vCPU/128-GB configuration with a 224-GB system disk and eight 2-TB log disks recovered healthy collection. Commercial endpoint correction restored Mobile User, Explicit Proxy and HIP logs. The October TCP forwarding-drop incident remains unresolved.

## Engineering details

- Eight 2-TB disks are 16 TB nominal capacity, not guaranteed usable storage. Retained history improved from about two to seven days; 30 days remains a goal.
- A failed 2-TB system-disk enlargement required a roughly 24-hour-old VMDK recovery and synchronization from standby.
- Trial plugin downgrade 6.2.0-h2 to 6.1.0-h2 failed to fix logging and introduced an Explicit Proxy commit error; restoring 6.2.0-h2 restored commits.
- The October 15 path was TCP BSD syslog 5014 through an F5 VIP to three healthy Cribl workers; two observed TCP connections used two workers.
- Over approximately 60 seconds, sent increased 448,991 and dropped 2,521,016, about 7,483/s and 42,017/s. Queue rose 16,344 to 16,384.
- October 21 quota adjustment (summary 30% to 20%, detailed 60% to 70%) was planned as of the review, not completed.

## Remaining evidence

Need TCP incident root cause/change/retest, final collector topology and normalized retention evidence. Dedicated collectors remain a design, not six installed devices.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 3 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)

[Additional engineering view](recovery-versus-forwarding.md)

## Independent engineering exercise

[Independent logging measurement lab](measurement-lab.md) · [Read-only diagnostic reference](measurement-checks.cli.txt) — executable synthetic counter analysis and validation.
