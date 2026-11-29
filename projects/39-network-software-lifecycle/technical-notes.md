# P39 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Recurring maintenance; record-specific completion. Nineteen tagged records preserve requested releases and responsibility. Only later explicit outcomes establish completion; P31 and P12 contain stronger completion evidence for their specific work.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P39 — Network software lifecycle and vulnerability maintenance

The user created or received assigned work for PAN-OS, FortiOS and F5 platform maintenance; the requests explain CVE remediation, memory-leak fixes, Prisma compatibility and MFA capability as drivers. Plans use HA sequencing, inactive-data-center windows, Azure inclusion, device-by-device rebooting and common-template content schedules. These are concrete change-design responsibilities. Predicted one-to-two-second failover interruption in one FortiOS request is an estimate, not an achieved downtime measurement.

Dynamic-content work planned daily Apps and Threats downloads and WildFire schedule changes so content consistency supported HA synchronization. Vendor-update reachability was itself a firewall dependency. The software dates and source/target releases below preserve requested paths; only explicitly recorded later outcomes establish completion. A later observation of a target version on one device cannot be generalized to every device in an earlier request.


---

### Date and software/hardware register added in this review

Dates in this table are notification/context anchors unless explicitly labeled planned or observed. They are not automatically project start or completion dates. Source/target notation describes the change request. Exact builds absent from the source remain unknown.

| Date / context | Product or hardware | Recorded value | Evidence meaning |
|---|---|---|---|
| 2025-11-25 notifications, two related requests | PAN-OS | 11.1.9 → 11.1.14 | Requested maintenance for CVEs/memory leaks across data-center firewalls and Panorama. |
| 2025-12-04 notification | PAN-OS | 11.1.12 → 11.2.7-h4 | Requested Azure/AWS/two-data-center alignment for Prisma and bugs. |
| 2026-01-08 notification | PAN-OS | 11.1.12 → 11.2.7-h4 | Separate request listing two HA pairs and one Azure firewall; five devices of scope. |
| 2026-01-22 notifications | PAN-OS | 11.2.7-h4 → 11.2.10-h2 | Related maintenance requests; avoid double-counting canceled/replaced work. |
| 2026-01-26 notification | Panorama PAN-OS | 11.2.7-h4 → 11.2.10-h2 | Both manager estates included in the request. |
| 2026-05-14 notification; planned 2026-05-18, 07:00–11:00 with PST written | FortiOS | 7.2.11 → 7.4.12 | FortiManager-controlled regional maintenance request. Timezone label retained as written. |
| 2026-06-25 earliest notification | PAN-OS | 11.2.10-h7 → 11.2.12 | Expanded production request explicitly cites h7 as current; do not replace with h6 from another request. |
| 2026-08-27 notification | F5 platform software | 1.7.0-8741 → 1.8.4 | HA pair, one at a time, MFA/vulnerability driver; not a BIG-IP TMOS release claim. |
| 2026-09-03 notifications | PAN-OS | 11.2.10-h6 → 11.2.12 | Separate lower-environment and inactive-site production requests. |
| 2026-09-03 OOBM requirements | Existing Cisco Nexus 9K access switches | NX-OS 10.3.6 | Observed/stated existing access-switch context; new-core release not established. |
| OOBM design and October procurement update | FortiGate | Four 201G appliances | Planned two HA pairs, one per site; installation not confirmed. |
| OOBM design and October procurement update | Cisco Nexus | Four N9K-C93180YC-FX3 | Selected new vPC cores; N9K-C9348Y12C-SE1 was evaluated, not established as purchased. |
| Logging expansion, earlier September/October evidence | Panorama VM | 32 vCPU; 128 GB RAM; 224 GB system disk; 8 × 2 TB log disks | Implemented/recovered configuration; capacity is nominal, not guaranteed usable retention. |
| 2026-10-09 notification | FortiOS | 7.4.12 → 7.4.13 | CVE maintenance; broader five-site completion separately reported. |
| 2026-10-13 notification and later conversation | Prisma Access / Cloud Services plugin | Service 6.1.0; plugin 6.2.0-h2 → trial 6.1.0-h2 → restored 6.2.0-h2 | Trial did not solve logging and caused a commit incompatibility; commercial endpoint correction restored logs. |
| 2026-10-15 diagnostic context | PAN-OS | 11.2.12 | Observed forwarding-troubleshooting context. |
| SCCM/MECM threat investigation | Apps and Threats | 8947-9281; threat ID 40004 | Content/threat context, not a PAN-OS version or proof of fleet-wide deployment. |
| Five-site FortiManager migration request | FortiOS | 7.2 major-version context | Exact patch/build and final manager version not established. |
| Browser application access requests | Connected application | Release labels 2014x → 2025x | Application-owner upgrade context, not a network-engineer software installation accomplishment. |

## October 21 hardware, software and date additions

### VD030 — FortiGate firmware maintenance template in site operations documentation

**Recorded detail:** FortiOS 7.0.14 to 7.0.16

**Date/context:** Embedded note date 2024-12-02 09:07; scheduled dates remain MM/DD/YYYY placeholders

Visually verified maintenance-template content. It establishes documented maintenance planning/template experience, not completion of a statewide upgrade or actual downtime.

**Sources:** D0215 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

