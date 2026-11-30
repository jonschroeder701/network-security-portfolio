# P04 — Two-site out-of-band management redesign

**Status as of October 18, 2026:** Design / procurement; not deployed.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Separate management gateway functions from production data firewalls while retaining existing management subnets and switch capacity.

## My contribution

Owned multi-vendor architecture, migration requirements, hardware/link planning, management dependencies and procurement documentation.

## Supported outcome

By October 14, 2026 the HLD was complete, the LLD approximately half complete, quotes received and a purchase requisition/technology request submitted. Installation and production cutover are not established.

## Engineering details

- Four FortiGate 201G appliances form one HA pair per site; four Nexus N9K-C93180YC-FX3 switches form one vPC core pair per site. Four existing management-access switches are retained.
- One VDOM per site; no management VLAN stretching across sites, no tier VLAN sharing and no overlapping address spaces separated by virtual systems.
- Preserve gateway subnets during migration. Internal OSPF area 0 and Internet static-default intent are documented; adjacency placement, authentication, filtering, BFD and metrics need LLD resolution.
- Dual A/B power, port-side exhaust, OM4, vendor-specific optics and two heartbeat paths are requirements.
- The accessory spare allowance is 25%, rounded per SKU. Full-chassis sparing belongs to P32.
- Acceptance requirements include a 15-minute management-access target, 30-minute loss-of-management rollback threshold and at most one-minute route convergence. These are targets, not measured results.

## Remaining evidence

Need final LLD, Internet handoff verification, reconciled BOM/cable schedule, procurement outcome and cutover/acceptance evidence. Simultaneous failure of both new cores at one site has no alternate management route in the accepted design.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 0 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)

[Additional engineering view](routing-ownership.md)

## Engineering deep dive

[Detailed architecture and LLD decisions](engineering-design.md) · [Implementation and acceptance runbook](engineering-runbook.md) · [Read-only CLI reference](operational-checks.cli.txt)

## Independent engineering exercise

[Independent gateway and return-path lab](gateway-lab.md) — fictional staged configuration, routing and acceptance worksheet.
