# P01 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status (November engineer confirmation):** This eight-PA-3440 project completed with zero downtime, with later VPN failover confirmed. The secondary-site completion was reported on August 25, 2026, and primary-site completion on October 6. Static ARP and physical/HA follow-up were addressed. A separate PA-3200-to-PA-5400-family refresh also completed with zero downtime; these are not alternative model descriptions of one project.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P01 — Data-center Internet/VPN hardware refresh, with model and date reconciliation

### Personal execution already established

Earlier project records describe the user's hardware refresh work, port changes, HA planning, configuration validation, cutover participation and subsequent troubleshooting. The new recording adds detailed planning evidence. The replacement-device workbook identifies eight target PA-3440 appliances: six replaced PA-5220 appliances and two replaced PA-3250 appliances. Mirrored/transposed rows in the workbook must not be counted as additional devices. Other appliance models in the broader inventory belong to other projects unless a source explicitly links them.

The planning session on 21 August 2026 concerns the secondary data center's Internet and VPN firewall pairs. Later updates report the secondary-site cutover on 25 August and primary-site completion on 6 October. These are source-reported project dates; the recording itself is not the cutover.

### Planned sequence and engineering complexity

The plan treated each HA pair as a staged operation with verification before moving to the next pair. It addressed preserving a known active path, moving selected physical connections, administratively controlling switch-facing production ports, checking the new pair's configuration/HA state, and using suspension/activation deliberately. It included a rollback gate before advancing to the second pair.

Pre- and post-change checks covered high availability, interfaces and link state, aggregate Ethernet/LACP, switch port channels, routing, BGP and OSPF state, IKE/IPsec SAs, Panorama connectivity, sessions, counters and traffic logs. The planning also examined front-panel differences between legacy PA-5200/PA-3200 families and PA-3440 replacements. Copper-to-fiber/port remapping affected aggregate-Ethernet membership and HA link-monitor definitions. This is a physical/logical dependency, not merely a device-config copy.

Rollback planning called for disabling the new production-facing path, restoring original cabling, confirming the original pair's HA state and restoring its service path. The detailed public runbook uses generic pair/port names and state-based gates because reproducing private cabling maps is unnecessary. It remains a reconstructed planning pattern, not instructions to execute blindly against a live device.

### Observed results and follow-up

The secondary-site refresh was later reported successful with an ARP-related issue addressed. The primary-site completion update identifies a static-ARP move/fix, temporary single-connected VPN operation, subsequent unsuspension and successful failover. These recovery steps belong in the accomplishment and demonstrate follow-through. They should not be erased by a generic claim of an issue-free cutover.

A separate 20 August conversation compared 16 old/new device-state archives for the two data centers' Internet/VPN pairs. That is 16 archives, not 16 unique appliances. Assistant comparison findings about policy parity are analysis results, not a direct witnessed acceptance test. PAN-OS 11.1.13 and 11.2.10 appear in the corresponding configuration evidence; a schema field alone is insufficient to establish runtime patch level.


---

### AU16 Palo Alto hardware refresh and physical/logical dependencies

The user tracked replacement staging, basic configuration, Panorama/support-portal registration, software/dynamic updates, rack/PDU documentation, running-config migration, device-group/template pushes, HA health, old/new comparison and approved changes. A colleague performed some racking at one site; that is distinct from the six-site refresh where the user explicitly did the racking.

New HA pairs initially showed nonfunctional/link-down because monitoring expected production interfaces that were not yet cabled. Temporarily disabling link/path monitoring until cutover resolved the staging condition. Copper/fiber port-layout differences required aggregate-member remapping and corresponding HA monitor-reference changes.

An August cutover exposed an upstream router that did not learn all NAT-related ARPs. Pinging individual addresses populated ARP but was not scalable; later confirmation reports that site's Internet/VPN migrations completed successfully without outages. The archive incident remains part of the troubleshooting history.

A second site's cutover was reported completed on 6 October. External connectivity issues were caused by static ARPs on upstream routers and resolved by relocating them. VPN firewalls were temporarily left single-connected to avoid further business-hour risk; later they were unsuspended and failover-tested successfully. Do not describe every refresh step as incident-free or silently turn the temporary cabling state into final fully redundant physical topology.

## October 21 hardware, software and date additions

### VD019 — Panorama cached/template configuration detail versions

**Recorded detail:** 10.2.3; 11.0.0; 11.0.2; 11.0.3; 11.1.0; 11.1.2; 11.1.5; 11.1.6; 11.1.9; 11.1.12; 11.1.13; 11.1.16; 11.2.7; 11.2.10

**Date/context:** Device-state source archives; per-member snapshot timestamps not treated as a common deployment date

Archive members contain historical template/detail-version attributes. These values must not be flattened into a list of simultaneously running releases. Generic content minver attributes were excluded.

**Sources:** D0518, D0519, D0520, D0521, D0526, D0529, D0531, D0553 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

