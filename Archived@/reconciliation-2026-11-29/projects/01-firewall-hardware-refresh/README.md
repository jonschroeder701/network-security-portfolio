# P01 — Two-data-center Internet and VPN firewall refresh

**Status as of October 18, 2026:** Completed; follow-up failover confirmed.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Replace aging Internet/VPN firewalls while preserving effective configuration, routing, NAT, HA and centralized management across two data centers.

## My contribution

Prepared replacement configuration and device inventories, reconciled local versus Panorama ownership, planned physical cutover gates, participated in cutovers and resolved post-cutover dependencies.

## Supported outcome

Both site cutovers were later reported complete. The secondary-site completion was reported on August 25, 2026, and primary-site completion on October 6. Static-ARP and physical/HA follow-up were addressed; subsequent VPN failover testing succeeded.

## Engineering details

- The latest replacement workbook identifies eight PA-3440 targets: six replace PA-5220 and two replace PA-3250 devices. This supersedes the earlier broad PA-5400-series description.
- Four HA pairs span two sites. Sixteen old/new configuration archives are evidence snapshots, not sixteen unique deployed appliances.
- Local interface/zone ownership initially caused policy-push failures despite successful template pushes. Reconcile the effective configuration before moving cables.
- Copper/fiber differences affected aggregate members and HA monitoring. Staging link-monitor state must be distinguished from an actual production fault.
- NAT-related ARP behavior and upstream static ARP placement affected connectivity. The second site temporarily used single-connected VPN service before later HA follow-up.

## Remaining evidence

No measured all-site outage duration, complete final cable map, or independently captured acceptance bundle is attached. One site reported no outages; do not generalize that to an issue-free program.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 5 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
