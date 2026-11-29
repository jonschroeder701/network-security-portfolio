# P04 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Design / procurement; not deployed. By October 14, 2026 the HLD was complete, the LLD approximately half complete, quotes received and a purchase requisition/technology request submitted. Installation and production cutover are not established.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P04 — Two-data-center out-of-band management network design and procurement

### Purpose and personally assigned scope

The user designed a separate management-network path to move management gateway functions away from the existing Palo Alto data firewalls. The September requirements document explicitly assigns the router, Internet-switch, DCI-switch, management-switch, Palo Alto, FortiGate, new Nexus, monitoring and authentication changes to the user. The user also owns device-management validation; final technical acceptance is shared with the manager. These are responsibilities and design decisions, not proof that the deployment had occurred.

The latest October 14 update reports the HLD complete, the LLD approximately halfway complete, vendor quotes received the preceding week, and the purchase requisition and technology request submitted. Finance processing remained a dependency. No later completed physical installation, production cutover or acceptance result is established in the retrieved evidence.

### Hardware, software and physical design

- Four FortiGate 201G appliances: one active/passive HA pair per data center, serving both management tiers at that site.
- Four Cisco Nexus N9K-C93180YC-FX3 switches: one new vPC core pair per site. An N9K-C9348Y12C-SE1 alternative was evaluated; evaluation is not evidence of purchase or installation.
- Four existing Nexus 9K management-access switches, two per site, were described on **NX-OS 10.3.6** in the September 3 requirements source. That version belongs to the existing access-switch context; it does not establish software on the newly procured cores.
- Existing access switches support LACP dual-homing to the new vPC pairs. The user reported sufficient access capacity and no existing management switch that had to remain single-homed.
- Required physical details include port-side/hot-aisle exhaust, dual A/B power feeds to every device, OM4 fiber, separate vendor-branded optics at appropriate endpoints, and a port-to-port cable/optic/speed/length matrix.
- The 25% spare allowance applies to accessories, rounded up by SKU, not to production chassis. Strategic full-hardware sparing is a separate project.
- Site-specific quotes, procurement paperwork, rack arrangements, physical/logical/vPC diagrams, rack elevations and before/during/after migration views are part of the documentation scope. Financial values and internal rack identifiers are omitted.

### Routing, Layer 2, security and migration constraints

The intended inside connectivity uses 10 Gb links and a FortiGate LACP aggregate across the Nexus vPC pair. Each firewall is also to connect to both Internet switches. The Internet-side aggregate/handoff details required verification against running configuration. The management gateways move to the FortiGates without renumbering their existing subnets. The source says no stretched management VLANs between data centers, no VLAN sharing between the two tiers, and no overlapping addresses currently separated by virtual-system boundaries.

The design uses separate Internet and internal-enterprise paths. Static defaults toward upstream routers were the stated Internet-side intent; OSPF area 0 was the internal routing intent. Internal BGP was excluded from the stated design; possible future external VPN tunnels might use BGP. OSPF adjacency placement, authentication, transit masks, BFD, route filtering and final metrics remained items to validate. Preserve these as unresolved LLD decisions rather than inventing deployed routing.

The new firewall cluster uses one VDOM per site, centralized FortiManager management and FortiAnalyzer logging. Two HA heartbeat paths were required. The existing reference cluster had no monitored interfaces; adding interface monitoring to the new design was considered, not confirmed. Planned security controls include local-in restrictions for administrative access and FortiGate security profiles on policies. Required shared services include DNS, NTP, directory/authentication services, SNMP, syslog/SIEM, SolarWinds, NetBox, FortiManager, FortiAnalyzer, Panorama, backup, patch, certificate and vendor services.

The source configuration split matters to migration planning: security rules, objects and basic services were Panorama-managed; interfaces, virtual routers and tunnels were local. Existing management access depended on GlobalProtect/Prisma, a remote-support platform and local networks. The design therefore requires both policy migration and physical/routing separation; simply moving Panorama objects would not complete the project.

### Acceptance and rollback requirements

Separate maintenance windows were intended for the two sites, with both tiers moved together at each site. Routing and policies were to be staged where possible. Direct gateway transfer requires avoiding simultaneous duplicate gateway ownership and allowing ARP convergence. The source requirements allow a short interruption with a 15-minute management-access target, a 30-minute loss-of-management rollback threshold, and route convergence of one minute or less. These are requirements, not achieved measurements.

The required tests cover each firewall, each new core, an Internet switch, DCI path, access uplink, inter-site connectivity and dependencies such as authentication, DNS and NTP. Session survival through HA failover is an acceptance requirement. SolarWinds monitoring and FortiGate traffic logs are validation inputs. The source records a management-accepted lack of an alternate management route if both new cores at one site fail simultaneously; this is a design limitation, not a claimed disaster-recovery test result.


---

### P04 Additional out-of-band architecture and bill-of-materials detail

The planned design moves out-of-band interfaces from a Palo Alto virtual-system/virtual-router boundary to FortiGate HA pairs, with OSPF toward the DCI rather than BGP. Existing management addressing is intended to remain. The handoff includes redundant routers, Internet switches and out-of-band firewalls, with redundant Nexus core links/vPC. These are requirements/design decisions, not a completed physical migration.

The bill of materials identifies four FortiGate 201G appliances and four Nexus N9K-C93180YC-FX3 switches, two of each type per data center. Optical planning includes 40 Cisco 10GBASE-SR optics with an order allowance of 50, 16 Fortinet 10GBASE-SR with an allowance of 20, and eight 40G short-range bidirectional optics with an allowance of ten. Cable planning includes 28 OM4 10-meter LC-LC cables with an allowance of 35 and four longer OM4 peer links. Copper/power quantities include spares, but one short-copper quantity differs between required and order columns and should be reconciled rather than silently normalized.

Design work also covers airflow, power/PDU feeds, spare allowance, handoff media, rack/cable documentation, management-interface choices, high-/low-level diagrams, migration sequencing and a consolidated Visio deliverable. Actual rack locations, VLANs, subnets and cabling identifiers are omitted. Procurement timing and approved/purchased status are not assumed.

## October 21 hardware, software and date additions

### VD005 — Existing FortiGate OOBM reference appliances

**Recorded detail:** FortiGate 201F; FortiOS 7.4.11, build 2878; raw release token 260126

**Date/context:** Configuration exports supplied for the September 2026 design review; exact export clock absent from header

Two source configurations have the same explicit config-version header. These are existing reference appliances, separate from the proposed FortiGate 201G hardware. The release token is not an implementation date.

**Sources:** D0488, D0490 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD006 — Cisco Internet edge routers

**Recorded detail:** ASR1001-X; IOS XE configuration version 17.9; boot image asr1001x-universalk9.17.09.05a.SPA.bin

**Date/context:** 2026-09-01 filename snapshots; configuration-change headers 2026-02-24 and 2026-08-11

Four supplied router configurations identify the hardware PID and configured boot image. The boot path is not independent proof of the running patch release. Two NVRAM timestamps predate the running-config changes; neither timestamp is treated as the OOBM deployment date.

**Sources:** D0498, D0499, D0500, D0503 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD007 — Cisco Nexus Internet-layer configuration references

**Recorded detail:** NX-OS 10.3(6); BIOS 05.46

**Date/context:** 2026-09-01 device snapshots; last configuration changes 2026-08-27

Four supplied configurations explicitly pair the NX-OS and BIOS values. No hardware PID is inferred from a role-based hostname.

**Sources:** D0484, D0485, D0486, D0487 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD008 — Cisco Nexus DCI configuration references

**Recorded detail:** NX-OS 10.3(6); BIOS 01.09

**Date/context:** 2026-09-03 snapshots; last changes 2026-08-31 or 2026-09-03

Four DCI source configurations preserve software and BIOS as distinct observations.

**Sources:** D0489, D0491, D0494, D0495 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD009 — Cisco Nexus existing management/core references

**Recorded detail:** NX-OS 10.3(6); BIOS 01.09

**Date/context:** 2026-09-01 and 2026-09-03 snapshots

Multiple management/core configuration references share this pair. Repeated exports and commands do not establish additional devices.

**Sources:** D0496, D0497, D0501, D0502, D0504, D0505, D0506, D0507, D0509 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD025 — OOBM design model selection boundary

**Recorded detail:** FortiGate 201G; selected N9K-C93180YC-FX3; N9K-C92348GC-FX3 appears in a question/options list

**Date/context:** Questionnaire properties: created 2026-09-01T21:47:00Z; modified 2026-09-03T00:09:00Z

An alternative named in a questionnaire is not promoted to purchased or deployed hardware. The selected-model evidence and proposed-versus-installed distinction remain authoritative.

**Sources:** D0508, D0469, D0470 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

