# P17 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Lab built; training delivered. One built lab and a delivered class are confirmed. Integration-server and WAN checks were marked verified; a guide showed successful one-device installation/synchronization. Some Wi-Fi/licensing/comparison checks remained pending.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P17 specialized application application training lab, provisioning guide, and knowledge transfer

**Personal work:** The user states this material comes from a lab setup and training class they did. Their condensed notes explicitly say they designed and built the lab for field-service technicians. Two topology diagrams, the reversible firewall-swap procedure, a deployment-context guide, an escalation/contact directory and the legacy manufacturing workflow individually credit the user. A Fortinet setup guide contains multiple credits; the October 21 clarification confirms the supplied work was the user's. This establishes substantial personal design/build and documentation work; the author further confirmed ownership of all supplied project materials on October 21.

**Problem:** Provide a representative environment for staff to learn application networking, compare legacy Cisco ASA and replacement Fortinet arrangements, understand customer-side integration and remote-management requirements, and follow repeatable preparation and support procedures. The lab supported field-service training; the session outline also names Network Services and the NOC.

**Architecture and scale:** One lab with two interchangeable firewall arrangements, one explicitly mapped application server and two gaming terminals, a Cisco 2960-CX bank/access switch, an external Aruba AP for the ASA variant and integrated wireless for the FortiWiFi variant. WAN, external integration, inside/application and management functions are separate roles. The ASA and Fortinet devices are alternatives selected through power/cable changes, not an HA pair. Four Visio files contain twelve pages, including two blank pages and reference/partial layouts; those are documentation counts, not deployed network counts.

**Physical role translation:** The documented correspondence is Fortinet WAN to ASA Ethernet 2, Fortinet port 1 to ASA Ethernet 0, Fortinet port 2 to ASA Ethernet 1, and Fortinet port 3 to ASA Ethernet 3. The user-authored procedure covers both swap directions and changing the tablet's wireless association. The ASA AP cable remains attached to its documented PoE port during the swap to integrated wireless; no continued AP power or service is inferred while the ASA is off. No timed swap or zero-downtime outcome is provided.

**Fortinet provisioning:** The author-supplied guide documents PuTTY/Windows serial-console preparation, system/identity inspection, FortiManager central-management setup, default-reference cleanup, staging interfaces, model-device onboarding, seven visible metadata roles, group assignment, pre-provisioning script use, install validation, abstract-to-device interface mapping, installation, synchronization and default-route verification. A screenshot identifies FortiWiFi-40F with FortiOS 7.2.8 build 1639. The release is observed, not an upgrade result. The guide shows unmapped-interface errors, mapping selections, validation retry and a later successful one-device installation with synchronized configuration. An earlier revision-history screenshot contains failed entries, so successful pre-script execution must not be inferred from the instructional caption alone.

**Cisco and network-service detail:** The workbook records an ASA base configuration and excerpts covering VLAN interfaces, security levels, restricted management access, ACL binding, static routes, dynamic interface NAT, objects and DHCP/DNS settings. It records Cisco 2960-CX configuration and specific server/terminal/uplink connections. The bank/access network is diagrammed as untagged. FortiSwitch and Netgear sheets are explicitly unused alternatives, not evidence of additional concurrently deployed switches. The diagram labels the application server as terminal DHCP provider, while an ASA excerpt also includes inside DHCP; final active ownership is not resolved by this mixed working record.

**Application integration and security:** Documented traffic includes CSV import over SFTP, API request/return dependencies, operator browser access, translated application addressing, tablet DNS/web/API requirements, server-originated multicast, and separate administrative/FortiManager paths. Reference diagrams request an external interface address plus a separate application VIP on the same external subnet. All actual values, proprietary service-port associations and customer identifiers are omitted. These are networking/integration requirements, not evidence the user wrote the proprietary software, an API client or the bulk-import program. No new multicast routing protocol, cloud deployment or VPN tunnel implementation is established by the lab batch.

**Training and documentation:** The session outline organizes product/network context, deployment variants, escalation ownership, manufacturing workflows, lab resources/diagrams/workbook, firewall swap instructions, Fortinet configuration, ASA instruction, an application demonstration, physical-lab camera walkthrough, questions and feedback. Additional referenced server/tablet/onboarding documents were not supplied and their contents are not inferred. The user confirms doing the class; exact teaching role details, session count, attendees, duration and assessment results remain unspecified.

**Process and collaboration:** The contact directory maps functional ownership across network/systems engineering, field services, application development/product, customer experience/technical sales, support desks, server production and order processing. The manufacturing documents explain how the replacement platform adds Network Services firewall staging, FortiManager policy/device deployment and a configured-device handoff before quality checks and release. The user's credited documentation supports process understanding and knowledge transfer, without implying ownership of compliance approval, shipment execution or upstream Salesforce/NAV administration.

**Confirmed results and pending items:** The core lab was designed and built. The workbook marks connectivity to the integration server and WAN verified. The setup guide includes the successful install/sync example. Wi-Fi testing, licensing information, object/zone checks, an optional route and ASA/Fortinet/switch comparison checks remain pending in that workbook snapshot. A source mismatch between ASA security-level notes and a pasted CLI value is a current review finding, not a proven historical incident the user fixed. Preserve the confirmed successes and these boundaries together.

**Quantification and portfolio use:** One built lab, two alternate firewall arrangements, two explicitly mapped terminals, four main cable-role correspondences, six individually credited artifacts and one supplied provisioning guide are defensible source-derived facts. No participant totals, provisioning-time savings, reduced escalation rate, production migration count or outage-avoidance metric is supplied. The public starter uses newly authored generic diagrams, traffic intent and configuration placeholders; none of those new files establishes historical user automation or a newly executed lab.

## October 21 hardware, software and date additions

### VD018 — Training-lab switch and firewall diagram models

**Recorded detail:** FortiSwitch 108E; FortiGate 40F; drawing label 40FWF

**Date/context:** Diagram source; precise implementation date not supplied in the drawing labels

Direct diagram labels. The 40FWF label is retained as a source label and is not invented as a vendor part number. Separate FortiWiFi 40F/FortiOS 7.2.8 build 1639 evidence remains in the main inventory.

**Sources:** D0232, D0233 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD023 — Application lab/training meeting chronology

**Recorded detail:** Meeting notes dated 2025-02-14, 2025-02-20 and 2025-02-25

**Date/context:** Notes compiled 2026-09-24, 21:01–21:03 UTC according to DOCX properties

Embedded meeting dates and later document-creation dates are distinct. The proprietary application's product-family labels are not treated as numeric software builds.

**Sources:** D0225 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

