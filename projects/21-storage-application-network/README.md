# P21 — Storage, database and management network segmentation

**Status as of October 18, 2026:** Architecture and network deployment confirmed.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Add storage/application infrastructure without flattening storage, replication, database and administrative traffic into one segment.

## My contribution

Designed and deployed network segmentation, VLANs, SVIs, host access ports and existing-uplink extensions for the StorMagic/application initiative.

## Supported outcome

Personal architecture/deployment is confirmed. Later snapshots show the four VLAN roles active and database/management SVIs up/up at three captured sites; storage replication and failover acceptance are not supplied.

## Engineering details

- Four roles: storage mirror, storage access, database and systems management. Only database and management have addressed SVIs in the source change.
- Eight database access-port assignments represent four hosts with one attachment to each stack member; host bonding mode is unknown.
- Four separate iLO access assignments yield twelve access-port assignments in the source scope.
- Two existing trunks/port-channels were extended; they were not newly created by this change.
- Storage VLAN separation does not prove firewall isolation, jumbo MTU, multipathing or measured throughput.

## Remaining evidence

Need storage software/replication health, host teaming, failure tests and complete security-path evidence for stronger storage availability claims.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 3 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)

## Role-based switching and site handoff (consolidated case study)

The supplemental narrative reports a **five-site** storage/database network rollout. Mirror and storage-access roles were implemented as **Layer 2** VLAN paths without invented routing interfaces, while database and management used separate **Layer 3 SVIs**. Its captured example of four database hosts, eight data ports, four management ports and two extended existing trunks describes **one site**, not aggregate fleet totals. Port configuration and host attachment are separate checks; working storage replication, host bonding mode and failover were not established by the network evidence.

The more detailed [source narrative](../../Archived@/pre-consolidation/projects/segmented-storage-network/README.md), [L2/L3 engineering decisions](../../Archived@/pre-consolidation/projects/segmented-storage-network/engineering-notes.md), [synthetic switch example](../../Archived@/pre-consolidation/projects/segmented-storage-network/switch-example.cli.txt), and [recorded validation](../../Archived@/pre-consolidation/projects/segmented-storage-network/validation.md) are retained under `Archived@`.
