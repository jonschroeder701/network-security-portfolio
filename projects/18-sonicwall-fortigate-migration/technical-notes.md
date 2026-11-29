# P18 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Completed personal migration. Two-site migration is directly confirmed. Final firmware, measured interruption and complete HA/tunnel acceptance outputs are not supplied.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P18 Two-site SonicWall-to-FortiGate firewall migration

**Personal ownership and outcome:** The user directly confirms performing the migration at two regional sites. This is completed-work experience, not merely a proposed replacement. Exact service interruption, dates, final target firmware, HA acceptance and every rule/tunnel retention decision are not supplied.

**Problem and technical scope:** Replace different legacy SonicWall environments while accounting for local LAN/WAN roles, separate application zones, DHCP/DNS, source/destination NAT, firewall access rules, IPsec selectors/crypto and remote/cloud application connectivity. The source platforms are NSA 220 with SonicOS Enhanced 5.9.1.10-1o and TZ 350 with SonicOS Enhanced 6.5.4.15-117n. The user's condensed record lists four FortiGate 71F appliances, two per site, and contains managed-switch-style VLAN assignment excerpts. Final HA mode is not established solely by the appliance pairs.

**Configuration evidence and scale:** Two exports contain 121 and 213 access-rule records (334 combined), and 21 and 34 NAT records (55 combined). The source has 294 enabled access rules and 51 enabled NAT records; others are disabled. These include management/default/automatically generated entries and must not become a claim of 334 manually migrated rules. Five enabled site-to-site definitions appear across the two sources, with IKEv1/IKEv2, differing selectors, lifetimes, DH/ECP/PFS and encryption/integrity settings. Runtime tunnel snapshots do not establish five active tunnels or replacement acceptance. Legacy HA is disabled/None in both sources.

**Cloud and application context:** Team-authored diagrams identify AWS Site-to-Site VPN and EC2, local firewall DHCP/gateway responsibilities and an additional remote application path at one site. Revised source content changes the cloud account label and subnet without changing diagram connections. Cloud WAN fields remain TBD, and service requirements are marked subject to change. SSH/RDP, messaging, dashboards and observability endpoints appear as application-network requirements, not proof of workload/platform administration. An empty/default AWS API section in the diagnostic export is not API-integration evidence.

**Documentation and attribution:** The condensed refresh notes credit the user; the topology drawings credit another engineer. No FortiConverter, Python, Terraform, Ansible, TAC escalation or independent cloud-resource provisioning is established. The detailed addendum preserves source DHCP/interface differences, NAT classifications and snapshot limitations without inventing incidents or fixes.

## October 21 hardware, software and date additions

### VD015 — Legacy SonicWall NSA appliance

**Recorded detail:** NSA 220; SonicOS Enhanced 5.9.1.10-1o; ROM 5.0.5.6; SafeMode 5.0.4.5; Hardware IRV 24.00.04

**Date/context:** Firmware-history entry 2020-01-07 14:23:18.384; diagnostic runtime contains August 2025 events

Direct legacy baseline and hardware revision fields. The older firmware-history timestamp is not the firewall migration date or proof the user installed that firmware.

**Sources:** D0221 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD016 — Legacy SonicWall TZ appliance

**Recorded detail:** TZ 350; SonicOS Enhanced 6.5.4.15-117n; previous-version field 6.5.4.13; ROM 5.6.2.2; SafeMode 6.2.3.12; Hardware IRV 133.00.04

**Date/context:** Diagnostic snapshot; precise collection date not established here

Direct legacy firmware and hardware-revision observations, separate from the new FortiGate 71F deployment.

**Sources:** D0224 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD017 — SonicWall historical firmware records

**Recorded detail:** 6.5.4.4-44n; 6.5.4.13-105n; 6.5.4.11-97n build reference

**Date/context:** History entries include 2020-11-28 19:36:53.432 and 2024-10-16 17:39:09.288

Historical/build references in the diagnostic report. They are not a personally performed upgrade sequence or the current runtime value.

**Sources:** D0224 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

