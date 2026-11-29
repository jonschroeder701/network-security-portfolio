# P19 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Personal delivery confirmed across six sites. Personal six-site delivery is directly confirmed. One captured cutover ended with the downstream network reconnected, no SolarWinds nodes down and a healthy application-floor observation; this is not an all-site zero-downtime metric.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P19 Six-site network and data center hardware refresh

**Personal ownership:** The user explicitly confirms hardware refreshes for six sites, personally installing equipment in server racks, configuring all network hardware, shipping equipment and participating in cutover. A December 2024 transcript separately corroborates two early rack builds and shipment. Do not reduce the full six-site statement to the smaller attachment sample or to shadowing.

**Problem and complexity:** Modernize legacy infrastructure supporting availability-sensitive regulated applications. Site designs vary between Layer 2, Layer 3 and hybrid distribution; custom UDP forwarding, endpoint reenrollment/readdressing, narrow overnight windows, end-of-day processing, remote hands/console access and power/UPS dependencies constrain migration. User responsibility covers physical and network delivery; server OS/database/virtualization administration and sole architecture authorship are not independently established.

**Staging and logistics:** Team correspondence describes a restricted staging-to-production VPN, production-network changes, network/server preconfiguration and functionality checks. Replies confirm established staging tunnels and later completed preconfiguration, power-down and shipment for two sites. The user confirms the rack/configuration/shipping work; the correspondence alone does not prove the user personally built those tunnels or migrated databases. Production integration was a separate change phase.

**Cisco detail:** A two-member C9300-48T/IOS XE 17.5 reference contains 96 trunk ports with root guard/storm control, Rapid PVST, static EtherChannel (`mode on`) to the core, EIGRP with passive-interface/stub/connected-redistribution settings, 17 SVIs (16 addressed), four extended ACLs and 36 helper statements plus custom UDP forwarding. AAA/RADIUS/local fallback, loopback management sourcing, SSH, HTTPS, NTP, syslog, SNMP traps and configuration logging are present. The file has other last-change metadata, but the October 21 clarification attributes the supplied configuration work to the author. It has no BGP process; BGP is wider network context.

**Topology evidence:** Three CDP workbooks contain 172, 120 and 70 data rows, or 362 link observations; respective unique neighbor IDs are 81, 57 and 35. Many devices appear on two links, a core appears repeatedly across local distribution devices, and snapshots overlap. The workbooks do not establish 362 physical devices or cable moves. The legacy and replacement snapshots at one site have different collection scopes, so absent rows do not prove migration loss. The PowerShell parser and workbooks are attributed to a colleague.

**Recorded cutover outcome:** One August 2025 cutover includes user participation with another engineer and field technicians. The note records deferring a conflicting reboot, checking routing/VPNs, controlled trunk/power/fiber work, remote console access, clock/VLAN checks, reconnecting one downstream switch before the rest, NOC updates and adding replacement equipment to SolarWinds. The downstream network is reconnected, SolarWinds shows no nodes down and the application floor looks healthy. Specific commands/actions are often attributed to colleagues. UPS RADIUS login remains a separate open server-policy follow-up. Zero downtime, measured outage duration and all-site acceptance are not established.

**Troubleshooting and team work:** The user and colleague discuss a separate secondary-WAN NAT problem; no fix is recorded. FortiAnalyzer certificate acceptance is noted as a communication dependency. Earlier cable-vendor troubleshooting and planned ADVPN certificate/manager changes are the colleague's account, not user-owned resolutions. The user records knowledge transfer, requests access to topology material/change templates and seeks involvement as an engineering backup. Work spans network engineering, systems, NOC and field services without implying a formal management role.

**Design references:** Application-boundary diagrams and a separate proposed handoff/LAG migration show firewall/static-route and old/new-transit dependencies; the API port remains unknown and that implementation is not proved. An 18-page bid/markup set adds MDF/IDF, CAT6/CAT6A, single-mode fiber, LC, rack elevation, patching and labeling context. No original facility layout is reproduced, and building-cabling authorship/installation is not claimed.



---

### P19 — Six-site hardware refresh: additional Catalyst evidence

The user personally installed equipment into racks, configured all network hardware, shipped it to the destination sites and participated in cutover for six sites. The new fragments support that already-established project. They do not add two more sites to the six-site total.

The 215-line Catalyst configuration fragment provisions two C9300-48T stack members, stack auto-upgrade and stateful switchover. It includes IP routing, management VRF address-family structure for IPv4 and IPv6, rapid PVST with priority 24,576, RADIUS with local fallback, SSH/HTTPS management, logging, SNMP traps, errdisable recovery at 120 seconds and UDP forwarding/relay settings including 22,046, 16,001 and BOOTP server traffic.

Control-plane class names appear in the configuration. Their presence does not establish that the user designed a custom CoPP policy. Similarly, an IPv6 management address-family stanza does not prove production IPv6 service deployment, and SSO configuration does not prove a witnessed failover. The fragment does not provide an IOS XE version. Its filename and configured site identity conflict; the evidence is retained as project-level configuration rather than assigned confidently to one named site.

The other new site note is only seven lines and largely an addressing reminder. It provides no independent hardware model, software version, project date, implementation result or additional site count. The inventory preserves this limitation rather than manufacturing an accomplishment from a filename.

## October 21 hardware, software and date additions

### VD013 — Six-site refresh Catalyst reference

**Recorded detail:** C9300-48T; two provisioned members; IOS XE configuration version 17.5

**Date/context:** Filename snapshot 2024-03-14; last configuration change 2024-01-18 10:31:24 EST; NVRAM update 10:31:26 EST

Historical reference configuration. These dates predate the later refresh work and do not date the user's cutover or imply an exact 17.5 patch.

**Sources:** D0211 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD014 — Existing switch models in refresh CDP evidence

**Recorded detail:** WS-C2950-24; WS-C2950T-24; WS-C2960+24TC-S; WS-C3750X-24

**Date/context:** CDP workbook snapshots; exact discovery date not established by the rows

Observed neighbor/platform values used in the existing network and port-mapping context. They are not all replacement hardware and do not establish that each model was newly installed.

**Sources:** D0208, D0209, D0210 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD024 — Final site migration working notes

**Recorded detail:** 2025-08-06 filename date

**Date/context:** Filename date, not a separately verified change-system execution timestamp

Notes explicitly describe the last migration for that site, existing-network CDP checks, replacement hardware handling and post-move verification. The date is added as a source anchor without assigning it to all six sites.

**Sources:** D0212 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD030 — FortiGate firmware maintenance template in site operations documentation

**Recorded detail:** FortiOS 7.0.14 to 7.0.16

**Date/context:** Embedded note date 2024-12-02 09:07; scheduled dates remain MM/DD/YYYY placeholders

Visually verified maintenance-template content. It establishes documented maintenance planning/template experience, not completion of a statewide upgrade or actual downtime.

**Sources:** D0215 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

