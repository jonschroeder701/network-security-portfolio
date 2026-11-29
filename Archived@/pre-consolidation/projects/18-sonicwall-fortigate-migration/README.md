# P18 — Two-site SonicWall-to-FortiGate migration

**Status as of October 18, 2026:** Completed personal migration.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Replace differing legacy site-firewall configurations while retaining required zone, NAT, VPN and application behavior.

## My contribution

Performed the firewall migration at two sites and reconciled legacy networking requirements against the replacement platform.

## Supported outcome

Two-site migration is directly confirmed. Final firmware, measured interruption and complete HA/tunnel acceptance outputs are not supplied.

## Engineering details

- Legacy exports describe NSA 220 / SonicOS 5.9.1.10-1o and TZ 350 / SonicOS 6.5.4.15-117n; replacement notes list four FortiGate 71F appliances.
- Two exports contain 334 access-rule records and 55 NAT records; 294 and 51 respectively are enabled. Defaults/automatic entries mean these are not counts of manually migrated rules.
- Five enabled site-to-site definitions appear; definition count is not a runtime tunnel count.
- Two appliances per site do not establish final HA mode; legacy HA was disabled in both sources.
- AWS/VPN/application diagrams are team-authored context, not proof of personal AWS resource provisioning.

## Remaining evidence

Need target configuration, final HA mode, firmware and application/VPN acceptance if publishing exact final state.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 0 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
