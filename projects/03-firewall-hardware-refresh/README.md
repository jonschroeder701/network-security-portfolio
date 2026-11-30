# P01 — Two-data-center Internet and VPN firewall refresh

**Status:** Completed across both data centers; all refresh cutovers had zero downtime (author-confirmed November 2026). Follow-up HA/VPN failover was verified.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Replace aging Internet/VPN firewalls while preserving effective configuration, routing, NAT, HA and centralized management across two data centers.

## My contribution

Prepared replacement configuration and device inventories, reconciled local versus Panorama ownership, planned physical cutover gates, participated in cutovers and resolved post-cutover dependencies.

## Supported outcome

Both site cutovers were complete: the secondary-site completion was reported on August 25, 2026, and the primary-site completion on October 6. The engineer subsequently confirmed zero downtime across these refreshes. Static-ARP and physical/HA follow-up were addressed; subsequent VPN failover testing succeeded. This project is **separate** from the PA-3200-to-PA-5400-family refresh documented in the other portfolio case study.

## Engineering details

- The replacement workbook identifies eight PA-3440 targets: six replace PA-5220 and two replace PA-3250 devices. These hardware details apply **to this PA-3440 project only**. A distinct PA-3200-to-PA-5400-family refresh is documented [separately](../48-palo-alto-datacenter-refresh/README.md).
- Four HA pairs span two sites. Sixteen old/new configuration archives are evidence snapshots, not sixteen unique deployed appliances.
- Local interface/zone ownership initially caused policy-push failures despite successful template pushes. Reconcile the effective configuration before moving cables.
- Copper/fiber differences affected aggregate members and HA monitoring. Staging link-monitor state must be distinguished from an actual production fault.
- NAT-related ARP behavior and upstream static ARP placement affected connectivity. The second site temporarily used single-connected VPN service before later HA follow-up.

## Remaining evidence

Zero downtime is directly confirmed by the engineer, but an independently captured, per-site outage-timing report, full final cable map and complete test bundle are not attached. Follow-up tasks and the zero-downtime outcome are both preserved; zero downtime does not mean the refresh required no post-cutover work.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 5 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)

## Engineering deep dive

[Detailed architecture and LLD decisions](engineering-design.md) · [Implementation and acceptance runbook](engineering-runbook.md) · [Read-only CLI reference](operational-checks.cli.txt)
