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

## Additional edge-to-cloud cutover analysis (consolidated case study)

The supplemental account describes the site's **DHCP/gateway, interface, NAT, ADVPN and OSPF** dependencies and application verification through a data-center hub. This is **on-premises network work**; it does not establish that I provisioned the cloud service behind the hub. The supplemental narrative reports an interruption of **less than one minute** during routing convergence, whereas the earlier P18 evidence lacks independent timing output. Preserve that as a reported observation—not a verified per-site outage metric. Appliance count alone does not establish the final HA design.

The original explanatory [case narrative](../../Archived@/pre-consolidation/projects/two-site-firewall-replacement/README.md), [technical routing decisions](../../Archived@/pre-consolidation/projects/two-site-firewall-replacement/engineering-notes.md), [cutover/rollback worksheet](../../Archived@/pre-consolidation/projects/two-site-firewall-replacement/cutover-review.md), [synthetic YAML intent](../../Archived@/pre-consolidation/projects/two-site-firewall-replacement/edge-migration.yaml), and [validation limitations](../../Archived@/pre-consolidation/projects/two-site-firewall-replacement/validation.md) remain available in `Archived@`.
