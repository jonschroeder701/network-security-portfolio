# Hardware, software and date evidence audit — October 21, 2026

This register supplements the detailed career inventory and its existing hardware/software and chronology tables. It preserves model/revision/build precision and source context without turning a boot image, proposal, historical cache or application dependency into a completed implementation claim. Supplied work is attributed to Jonathon Schroeder under his ownership clarification.

## Coverage

The audit indexed **566 uploaded file entries**. All **513 non-video entries** were accounted for: **421 distinct byte contents** and **92 exact duplicates**. Text, tables, configuration fields, archives and document metadata were extracted. **397 distinct images** were processed with OCR; significant model/version additions were visually checked. OCR returned no text for **71** images, so the image pass is not a guarantee that every visual contains no additional information.

The **53 recording entries** were indexed by filename/date. They were not replayed or retranscribed in this pass. Supplied written transcripts and previously documented meeting evidence were reviewed where available. Consequently, this is comprehensive coverage of the available non-video source files, with an explicit audio/video content gap rather than a claim that every frame or spoken word was re-reviewed.

## New or more precise evidence

| ID | Project | Component | Hardware/software/date detail | Date and meaning | Source IDs |
|---|---|---|---|---|---|
| VD001 | P24, P25 | Panorama Enterprise DLP plugin | 5.0.4 | 2026-10-08 08:50:19; 2026-10-14 08:54:36 and 09:16:34 (device clock; timezone not supplied in these lines). Explicit dlp: dlp-5.0.4 in show-system output. This establishes a plugin observation, not PAN-OS 5.0.4 or a completed DLP/CASB rollout. It does not retroactively identify the ambiguous 5.0.4 reference in a separate meeting. | D0097, D0064, D0065 |
| VD002 | P24 | Panorama runtime and logging database | PAN-OS 11.2.12; logdb-version 11.2.5 | 2026-10-08 and 2026-10-14. Runtime software and log-database schema are separate fields. The log database value is not another firewall release. | D0097, D0064, D0065 |
| VD003 | P24 | Panorama installed plugin inventory | vmware_vcenter 2.1.0; cloudconnector 3.0.3; vm_series 5.1.13; kubernetes 3.0.1 | 2026-10-08 and 2026-10-14. Installed-plugin observations in logging diagnostics. They do not establish separate deployment accomplishments or the versions of the external VMware/Kubernetes environments. | D0097, D0064, D0065 |
| VD004 | P24 | Cloud Services plugin downgrade checks | 6.2.0-h2 before; 6.1.0-h2 after | 2026-10-14 08:54:36 before; 09:16:34 after (device clock). Exact precheck/postcheck clock anchors supplement the broader October troubleshooting chronology. Later restoration to 6.2.0-h2 and recovery remain recorded in the main inventory. | D0064, D0065 |
| VD005 | P04 | Existing FortiGate OOBM reference appliances | FortiGate 201F; FortiOS 7.4.11, build 2878; raw release token 260126 | Configuration exports supplied for the September 2026 design review; exact export clock absent from header. Two source configurations have the same explicit config-version header. These are existing reference appliances, separate from the proposed FortiGate 201G hardware. The release token is not an implementation date. | D0488, D0490 |
| VD006 | P04 | Cisco Internet edge routers | ASR1001-X; IOS XE configuration version 17.9; boot image asr1001x-universalk9.17.09.05a.SPA.bin | 2026-09-01 filename snapshots; configuration-change headers 2026-02-24 and 2026-08-11. Four supplied router configurations identify the hardware PID and configured boot image. The boot path is not independent proof of the running patch release. Two NVRAM timestamps predate the running-config changes; neither timestamp is treated as the OOBM deployment date. | D0498, D0499, D0500, D0503 |
| VD007 | P04, P42 | Cisco Nexus Internet-layer configuration references | NX-OS 10.3(6); BIOS 05.46 | 2026-09-01 device snapshots; last configuration changes 2026-08-27. Four supplied configurations explicitly pair the NX-OS and BIOS values. No hardware PID is inferred from a role-based hostname. | D0484, D0485, D0486, D0487 |
| VD008 | P04, P42 | Cisco Nexus DCI configuration references | NX-OS 10.3(6); BIOS 01.09 | 2026-09-03 snapshots; last changes 2026-08-31 or 2026-09-03. Four DCI source configurations preserve software and BIOS as distinct observations. | D0489, D0491, D0494, D0495 |
| VD009 | P04, P42 | Cisco Nexus existing management/core references | NX-OS 10.3(6); BIOS 01.09 | 2026-09-01 and 2026-09-03 snapshots. Multiple management/core configuration references share this pair. Repeated exports and commands do not establish additional devices. | D0496, D0497, D0501, D0502, D0504, D0505, D0506, D0507, D0509 |
| VD010 | P13 | Cisco ISR routing reference | ISR4351/K9; IOS XE configuration version 16.9; boot statements 16.09.05 and 17.03.05 | Last configuration change 2026-06-08 15:50:18 UTC. Hardware PID and two configured boot image paths are directly present. The second boot statement is not evidence of a completed 17.3.5 upgrade. | D0561 |
| VD011 | P13 | Cisco Catalyst edge routing reference | C8500L-8S4X; IOS XE configuration version 17.6 | Last configuration change 2026-06-15 14:51:49 UTC; NVRAM update 2026-06-03 14:31:31 UTC. Direct PID and configuration-version observations. An exact installed patch release is not supplied in these fields. | D0564 |
| VD012 | P13 | Cisco Catalyst enterprise routing/switching reference | C9300-48T; two provisioned members; IOS XE configuration version 16.12 | Last configuration change 2026-06-03 07:28:07 PDT; NVRAM update 07:28:08 PDT. Separate context from the 17.5 six-site-refresh reference. Do not apply one version to every C9300 project. | D0565 |
| VD013 | P19 | Six-site refresh Catalyst reference | C9300-48T; two provisioned members; IOS XE configuration version 17.5 | Filename snapshot 2024-03-14; last configuration change 2024-01-18 10:31:24 EST; NVRAM update 10:31:26 EST. Historical reference configuration. These dates predate the later refresh work and do not date the user's cutover or imply an exact 17.5 patch. | D0211 |
| VD014 | P19 | Existing switch models in refresh CDP evidence | WS-C2950-24; WS-C2950T-24; WS-C2960+24TC-S; WS-C3750X-24 | CDP workbook snapshots; exact discovery date not established by the rows. Observed neighbor/platform values used in the existing network and port-mapping context. They are not all replacement hardware and do not establish that each model was newly installed. | D0208, D0209, D0210 |
| VD015 | P18 | Legacy SonicWall NSA appliance | NSA 220; SonicOS Enhanced 5.9.1.10-1o; ROM 5.0.5.6; SafeMode 5.0.4.5; Hardware IRV 24.00.04 | Firmware-history entry 2020-01-07 14:23:18.384; diagnostic runtime contains August 2025 events. Direct legacy baseline and hardware revision fields. The older firmware-history timestamp is not the firewall migration date or proof the user installed that firmware. | D0221 |
| VD016 | P18 | Legacy SonicWall TZ appliance | TZ 350; SonicOS Enhanced 6.5.4.15-117n; previous-version field 6.5.4.13; ROM 5.6.2.2; SafeMode 6.2.3.12; Hardware IRV 133.00.04 | Diagnostic snapshot; precise collection date not established here. Direct legacy firmware and hardware-revision observations, separate from the new FortiGate 71F deployment. | D0224 |
| VD017 | P18 | SonicWall historical firmware records | 6.5.4.4-44n; 6.5.4.13-105n; 6.5.4.11-97n build reference | History entries include 2020-11-28 19:36:53.432 and 2024-10-16 17:39:09.288. Historical/build references in the diagnostic report. They are not a personally performed upgrade sequence or the current runtime value. | D0224 |
| VD018 | P17, P23 | Training-lab switch and firewall diagram models | FortiSwitch 108E; FortiGate 40F; drawing label 40FWF | Diagram source; precise implementation date not supplied in the drawing labels. Direct diagram labels. The 40FWF label is retained as a source label and is not invented as a vendor part number. Separate FortiWiFi 40F/FortiOS 7.2.8 build 1639 evidence remains in the main inventory. | D0232, D0233 |
| VD019 | P01, P02, P14 | Panorama cached/template configuration detail versions | 10.2.3; 11.0.0; 11.0.2; 11.0.3; 11.1.0; 11.1.2; 11.1.5; 11.1.6; 11.1.9; 11.1.12; 11.1.13; 11.1.16; 11.2.7; 11.2.10 | Device-state source archives; per-member snapshot timestamps not treated as a common deployment date. Archive members contain historical template/detail-version attributes. These values must not be flattened into a list of simultaneously running releases. Generic content minver attributes were excluded. | D0518, D0519, D0520, D0521, D0526, D0529, D0531, D0553 |
| VD020 | P12 | F5 host internal platform components | Flannel 0.13.1; Multus 3.7.0; Kubevirt stage 2.7.2; K3SClusterInstall stage token 1.21.1.1.10.2 | Recorded installation-stage timestamps 2025-01-22 21:14:59–21:16:52; tenant-pending evidence 2026-08-26T23:07:03Z. Observed embedded platform component/stage strings in F5 diagnostics. These do not establish standalone Kubernetes administration or that the user installed the components in January 2025. The long K3S token is preserved without reinterpretation. | D0510, D0511 |
| VD021 | P15 | GlobalProtect host inspection dependency | OPSWAT 4.3.4400.0 | 2025-12-11 15:45:33.127 client-log event; support bundle filename 2025-12-12. Client diagnostic component observation, separate from the GlobalProtect client build 6.2.7-1047 already recorded. Unrelated personal/desktop application versions in the support bundle are not promoted to professional experience. | D0250 |
| VD022 | P41, P14 | Hosted firewall content/plugin inventory | PAN-OS 11.1.5-h1; DLP plugin 5.0.0; Applications/Threats 8935-9214; Antivirus 5071-5590; WildFire 946008-949962; URL filtering 20241122.20036 | 2025-01-22 10:53:53 PST filename timestamp. The CSV identifies each field separately. Content versions and plugin version are not operating-system versions. Four appliances are represented by eight virtual-system rows, as already reconciled. | D0285 |
| VD023 | P17 | Application lab/training meeting chronology | Meeting notes dated 2025-02-14, 2025-02-20 and 2025-02-25 | Notes compiled 2026-09-24, 21:01–21:03 UTC according to DOCX properties. Embedded meeting dates and later document-creation dates are distinct. The proprietary application's product-family labels are not treated as numeric software builds. | D0225 |
| VD024 | P19 | Final site migration working notes | 2025-08-06 filename date | Filename date, not a separately verified change-system execution timestamp. Notes explicitly describe the last migration for that site, existing-network CDP checks, replacement hardware handling and post-move verification. The date is added as a source anchor without assigning it to all six sites. | D0212 |
| VD025 | P04 | OOBM design model selection boundary | FortiGate 201G; selected N9K-C93180YC-FX3; N9K-C92348GC-FX3 appears in a question/options list | Questionnaire properties: created 2026-09-01T21:47:00Z; modified 2026-09-03T00:09:00Z. An alternative named in a questionnaire is not promoted to purchased or deployed hardware. The selected-model evidence and proposed-versus-installed distinction remain authoritative. | D0508, D0469, D0470 |
| VD026 | P14, P41 | Cleanup precheck Panorama VM runtime | PAN-OS/Panorama 11.1.6-h3; VMware ESXi VM mode; 16 CPUs; GUI-reported RAM 65 GB; device-license capacity 100 | Precheck screenshot; capture date not visible. Visually verified manager tooltip. RAM is retained exactly as displayed, not normalized to a presumed 64 GB allocation. The 100-device license is capacity, not the number of managed devices. This is a separate manager context from the later 32-vCPU/128-GB logging expansion. | D0271, D0306 |
| VD027 | P03, P12 | F5 BIG-IP GUI version and allocation | 17.1.3.2, Build 0.0.32, Point Release 2; CPU Count 8; Active CPUs 4 | 2026-08-17 15:37 PDT shown in GUI. Visually verified screenshot shows online/standby and in-sync at that instant. It does not establish the entire upgrade sequence or a performance outcome. The build number now supplements the earlier abbreviated PR2 notation. | D0538 |
| VD028 | P24, P05 | Prisma cloud service and active client setting | Prisma Access 6.1.0; service PAN-OS 11.2.7; active GlobalProtect App 6.3.3-1121; Applications & Threat content 9157-10279 | 2026-10-13 screenshot filename. Visually verified service-configuration page. These cloud-side fields are separate from Panorama 11.2.12 and from the historical endpoint client 6.2.7-1047. An active app setting is not proof that every endpoint had installed that build. | D0070 |
| VD029 | P27 | Palo Alto platform families visible in authored implementation KB | PA-850; PA-3250; PA-3260; PA-3440; PA-5220; PA-5260; PA-VM | KB revision metadata retained in the source register. Platform-family evidence from the rule implementation/push-scope screenshots. GUI filter counts are not physical appliance counts and do not establish separate hardware refresh projects. | D0458, D0463 |
| VD030 | P19, P39 | FortiGate firmware maintenance template in site operations documentation | FortiOS 7.0.14 to 7.0.16 | Embedded note date 2024-12-02 09:07; scheduled dates remain MM/DD/YYYY placeholders. Visually verified maintenance-template content. It establishes documented maintenance planning/template experience, not completion of a statewide upgrade or actual downtime. | D0215 |

## Earlier verified detail retained

The following existing inventory registers remain part of the evidence base. Their original evidence-status distinctions apply. New source observations above add precision and context rather than silently replacing a different project’s version.

## Hardware and software register

This register records observed, reported, comparison, target and proposed versions distinctly. It is an experience ledger, not a current production asset inventory or a recommendation to deploy old releases. Models in separate projects must not be merged into one bill of materials.

| Product/model | Version or hardware detail | Source/project context | Evidence status |
|---|---|---|---|
| Palo Alto PA-3440 | Eight replacement appliance rows | P01 replacement workbook | Target hardware; mirrored workbook rows deduplicated. |
| Palo Alto PA-5220 | Six legacy rows in same workbook | P01 | Legacy hardware being replaced. |
| Palo Alto PA-3250 | Two legacy rows; separate authentication logs also show this model | P01 / P15 distinct contexts | Do not count repeated appearances as additional devices. |
| Palo Alto PA-3260 | Four unique serials represented in eight rows/two virtual systems each | Hosted-workload inventory, 22 January 2025 | Four appliances; eight logical inventory rows. |
| PAN-OS on that PA-3260 inventory | 11.1.5-h1 | Direct software-version CSV field | More specific than 11.1.0 XML schema. |
| PAN configuration exports | Schema 11.1.0 with detailed 11.1.9 in 31 files, 11.1.5 in 15 files, 11.1.6 in 11 files, 11.1.13 in two files | Earlier cleanup/import/refresh exports | File counts, not devices; detailed field and schema kept distinct. |
| PAN configuration exports | Schema 11.2.0 with detailed 11.2.10 in four files | Earlier refresh/import exports | Same precision caveat; 63 XML/config files total across these groups. |
| PAN-OS/Panorama | 11.2.10, 11.2.10-h2, 11.2.10-h6 | Earlier dated operations/incidents | Source-specific contexts, not universal estate version. |
| Panorama | 11.2.12 on VMware | September 2026 logging conversation | Reported operating context. |
| PAN release comparison | 11.2.7-h8 versus filename 11.2.10-h8 / body 11.2.10-h2 | Comparison DOCX, metadata 15 January 2026 | Unresolved filename/body discrepancy; evaluation, not installed version. |
| Prisma Access managed service | 6.1.0 | October logging diagnosis | Reported service version. |
| Cloud Services plugin | 6.2.0-h2 → attempted 6.1.0-h2 → restored 6.2.0-h2 | P24 | Actual troubleshooting sequence; downgrade did not restore logging. |
| GlobalProtect client | 6.2.7-1047 | December 2025 support logs | Captured client build; not fleet count. |
| FortiGate 80F | Ten appliance entries across five migration sites | P16 | Model-prefix evidence; one later HA output independently corroborates model. |
| FortiOS | 7.0.14 | February 2025 migration working-session test device | Observed test context, not fleet release. |
| FortiGate 71F | Four listed appliances/two sites | P18 separate firewall migration | Inventory evidence; HA mode not inferred solely from pairs. |
| FortiWiFi 40F | FortiOS 7.2.8 build 1639 | Application training lab/author-supplied guide | Captured lab version. |
| FortiGate 201G | Four proposed appliances/two DCs | P04 OOBM | Proposed BOM, not installed inventory. |
| FortiOS | 7.4.12 and target 7.4.13 | P31 emergency maintenance | Later five-site completion reported; final version not independently verified on every device. |
| FortiManager | 7.6.4 in April; 7.4.6 in May | Earlier policy-block/install contexts | Separate reported contexts, not an inferred upgrade/downgrade sequence. |
| SonicWall NSA 220 | SonicOS Enhanced 5.9.1.10-1o | P18 legacy source | Direct diagnostic/config baseline. |
| SonicWall TZ 350 | SonicOS Enhanced 6.5.4.15-117n | P18 legacy source | Direct diagnostic/config baseline. |
| Cisco C9300-48T | Two-member stacks; earlier reference IOS XE 17.5 | P19 | New fragment has no version; do not assign 17.5 to it automatically. |
| Cisco N9K-C9332PQ | CDP neighbor model | P29 | One discovered-neighbor observation. |
| Nexus core | NX-OS 10.3(6), BIOS 05.51 | P29, September 2025 | Direct CLI output. |
| Nexus aggregation | NX-OS 9.3(10), BIOS 05.47 | P29 | Direct CLI output. |
| Nexus top-of-rack | NX-OS 9.3(10), BIOS 07.69 | P29 | Direct CLI output. |
| Cisco N9K-C93180YC-FX3 | Four proposed switches/two DCs | P04 | Proposed OOBM BOM. |
| Dell PowerEdge R630 | 10-drive/ESXi description | P29 host-facing interface description | Not independently physically verified; no ESXi version. |
| F5 BIG-IP | 17.1.3 | Both application WAF XML root fields | Export-level version precision only. |
| F5 BIG-IP | 17.1.3.2; separate PR2 context | Earlier application/F5 conversations | Separate more-specific observation; not inferred from XML. |
| F5 BIG-IP tenant bundles | 17.1.1.4 and 17.1.2.2 | August tenant-startup investigation | Image/bundle contexts, not healthy-runtime proof. |
| F5OS-A | 1.7.0-8741 affected; 1.8.3-23453 comparison | RADIUS GUI/SSH investigation | Version comparison. |
| F5OS-A | 1.8.4 | Host upgrade/rollback/retry | Upgrade target and later successful retry; specific incident sequence retained. |
| F5 tenant sizing | 2/4 vCPU; 7,680/14,848 MB RAM; 82/86 GB storage | Tenant-startup cases | Captured allocations, not performance benchmarks. |
| Panorama VM expansion | 32 CPUs; 128 GB RAM; 224 GB system disk; eight 2 TB logging disks | P24 | Implemented sizing; usable capacity/retention must use separate measurements. |
| PFS5100 | Packet-monitoring/TAP context | Archive recovery episode | Exact software release not provided. |
| FortiSwitch, FortiAuthenticator, FortiToken, Infoblox, NetBox, SolarWinds, Grafana, Cribl, Splunk, Ansible, Python, VMware, Azure/AWS, StorMagic | Exact product builds not established by this batch | Multiple operational/training contexts | Product exposure does not imply a known version or independent ownership of every feature. |

The historical PAN release comparison also documents risk evaluation around unknown TCP/UDP App-ID resource behavior, multi-vsys identifier/autocommit problems, Azure VM agent reboots, Elasticsearch/log availability, memory/page-allocation issues, Shared-object push/configd memory behavior, PA-3260 LACP/log-receiver problems, MTU/IPsec behavior, audit metadata and device-group display discrepancies. These are issues researched for code selection, not a list of failures the user personally experienced. The comparison's version inconsistency remains unresolved.
## Date and software/hardware register added in this review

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

### Adjacent software versions in the WSUS/download request

The April 1, 2026 request enumerated the following software download dependencies. The requester later reported downloads working and asked to cancel the request; the user consolidated network requirements in an April 4 work note. This table preserves versions because the user requested maximum factual detail. It does **not** imply these products were installed, upgraded or administered by the user. Some explanatory recommendations pasted into the request were AI-generated and are not treated as verified vendor requirements.

| Product / component as requested | Version as supplied |
|---|---|
| Microsoft Configuration Manager Console, Current Branch | 2503 |
| Microsoft Help Viewer | 2.3.28307 |
| Microsoft ODBC Driver 17 for SQL Server | 17.10.6.1 |
| Microsoft ODBC Driver 18 for SQL Server | 18.4.111 |
| Microsoft OLE DB Driver 19 for SQL Server | 19.3.50 |
| Microsoft OLE DB Driver for SQL Server | 18.7.4.0 |
| Microsoft Report Builder | 15.0.20283.0 |
| Microsoft SQL Server 2012 Native Client | 11.4.7001.0 |
| SQL Server 2014 Management Objects, x64 | 12.0.2000.8 |
| SQL Server engine | 2022, 64-bit; no separate engine build supplied |
| SQL Server 2022 Setup | 16.0.4236.2 |
| SQL Server Management Studio | v22 |
| SQL Server Reporting Services | 16.0.8969.32906 |
| System CLR Types for SQL Server 2014 | 12.0.2402.11 |
| System CLR Types for SQL Server 2019 | 15.0.2000.5 |
| Visual C++ 2013 Redistributable, x86 | 12.0.30501.0 |
| Visual C++ 2015–2022 Redistributable, x64 and x86 | 14.42.34433.0 |
| Visual Studio Installer | 4.0.2168.39045 |
| Visual Studio Tools for Applications 2019 | 16.0.31110 |
| VSS Writer for SQL Server 2022 | 16.0.1000.6 |
| Notepad++, 64-bit | 8.9.1 |
| Power BI Report Builder | 15.7.1813.16 |

## Source-by-source version and date register

Source IDs refer to this audit only. Source labels are sanitized; they do not expose original host/customer names. Document properties describe file history. A filename date is an evidence anchor, not proof of implementation. A configuration clock is retained as written, with its timezone when supplied. Upload dates are retained only in the JSON for provenance and are not project dates. Exact duplicates point to the already reviewed content. Blank fields mean no reliable value was extracted, not that the product had no version.

| Source | Context / format | Version evidence | Dates present | Review coverage |
|---|---|---|---|---|
| D0001 | P42; Nexus upgrade configuration reference (txt) | Not established by structured fields | Filename: 2026-10-20 | Content extracted |
| D0002 | P34; Regional connectivity troubleshooting capture (txt) | Not established by structured fields | Filename: 2026-10-19 | Content extracted |
| D0003 | P34; Regional connectivity troubleshooting capture (txt) | Not established by structured fields | Filename: 2026-10-19 | Content extracted |
| D0004 | P34; Regional connectivity troubleshooting capture (txt) | Not established by structured fields | Filename: 2026-10-19 | Content extracted |
| D0005 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | Filename: 2026-10-19 | Content extracted |
| D0006 | Multiple; Career/change/weekly-update source (json) | Not established by structured fields | Filename: 2026-10-18 | Content extracted |
| D0007 | Multiple; Career/change/weekly-update source (md) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0008 | Multiple; Career/change/weekly-update source (md) | Not established by structured fields | Filename: 2026-10-18 | Content extracted |
| D0009 | P27; Authored firewall training/knowledge-base source (mp4) | Not established by structured fields | Filename: 2025-10-10 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0010 | P01 / P02; Firewall hardware migration/import evidence (mp4) | Not established by structured fields | Filename: 2026-08-21 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0011 | Unassigned source context; Technical source; no project inferred from filename alone (mp4) | Not established by structured fields | Filename: 2026-02-12 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0012 | Unassigned source context; Technical source; no project inferred from filename alone (mp4) | Not established by structured fields | Filename: 2025-12-15 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0013 | Unassigned source context; Technical source; no project inferred from filename alone (mp4) | Not established by structured fields | Filename: 2025-12-19 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0014 | P05 / P06; Prisma browser/access migration source (mp4) | Not established by structured fields | Filename: 2025-12-17 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0015 | P28; Panorama log-rate automation session (mp4) | Not established by structured fields | Filename: 2026-09-25 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0016 | Unassigned source context; Technical source; no project inferred from filename alone (mp4) | Not established by structured fields | Filename: 2025-12-17 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0017 | Multiple; Career/change/weekly-update source (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0018 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0019 | P29; Nexus forwarding-path troubleshooting notes (txt) | version 10.3(6) Bios:version 05.51 ; version 9.3(10) Bios:version 05.47 ; version 9.3(10) Bios:version 07.69  | Running configuration last done at: Tue Aug 26 03:35:28 2025; Time: Tue Sep 16 11:15:16 2025; Running configuration last done at: Tue Sep 16 07:27:02 2025; Time: Tue Sep 16 11:19:28 2025; Time: Tue Sep 16 11:20:25 2025; Time: Tue Sep 16 11:22:59 2025; Time: Tue Sep 16 11:23:05 2025; Running configuration last done at: Tue Aug 19 03:40:57 2025; Time: Tue Sep 16 11:30:16 2025; Time: Tue Sep 16 11:30:21 2025; Time: Tue Sep 16 11:32:57 2025; Time: Tue Sep 16 11:33:02 2025 | Content extracted |
| D0020 | P30; Remote-access router reference (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0021 | P03; Management readdressing notes (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0022 | P19; Six-site refresh/operations source (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0023 | P19; Six-site refresh/operations source (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0024 | Multiple; Career/change/weekly-update source (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0025 | P22; Application/API network source (xml) | Not established by structured fields | Filename: 2026-09-14 | Content extracted |
| D0026 | P22; Application/API network source (xml) | Not established by structured fields | Filename: 2026-08-03 | Content extracted |
| D0027 | P22; Application/API network source (docx) | Not established by structured fields | document_created: 2026-09-30T07:15:00Z; document_modified: 2026-09-30T16:30:00Z | Content extracted |
| D0028 | P22; Application/API network source (pdf) | Not established by structured fields | pdf_creationDate: D:20260717105523-07; pdf_modDate: D:20260717105523-07 | Content extracted |
| D0029 | Unassigned source context; Technical source; no project inferred from filename alone (mp4) | Not established by structured fields | Filename: 2025-07-22 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0030 | Training / operations; Technical training source (mp4) | Not established by structured fields | Filename: 2025-05-23 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0031 | P16; Regional firewall migration/source baseline (mp4) | Not established by structured fields | Filename: 2025-02-24 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0032 | Training / operations; Technical training source (mp4) | Not established by structured fields | Filename: 2024-11-25 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0033 | Training / operations; Technical training source (mp4) | Not established by structured fields | Filename: 2024-12-30 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0034 | Training / operations; Technical training source (mp4) | Not established by structured fields | Filename: 2025-08-27 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0035 | Training / operations; Technical training source (mp4) | Not established by structured fields | Filename: 2025-05-23, 2023-11-30 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0036 | Training / operations; Technical training source (mp4) | Not established by structured fields | Filename: 2025-08-15 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0037 | Training / operations; Technical training source (docx) | Not established by structured fields | document_created: 2024-12-30T23:20:11.080Z; document_modified: 2024-12-30T23:20:11.080Z | Content extracted |
| D0038 | Training / operations; Technical training source (mp4) | Not established by structured fields | Filename: 2025-08-19 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0039 | P13; Intercompany VPN and routing source (xlsx) | Not established by structured fields | document_created: 2025-05-22T19:46:21Z; document_modified: 2025-08-14T16:03:22Z | Content extracted |
| D0040 | Training / operations; Technical training source (docx) | Not established by structured fields | Filename: 2024-11-25; document_created: 2024-11-25T20:04:29.987Z; document_modified: 2024-11-25T20:04:29.987Z | Content extracted |
| D0041 | P23; FortiSwitch configuration training (mp4) | Not established by structured fields | Filename: 2025-02-26, 2022-10-07 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0042 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | document_created: 2025-02-25T18:42:17.795Z; document_modified: 2025-02-25T18:42:17.795Z | Content extracted |
| D0043 | P23; FortiSwitch configuration training (docx) | Not established by structured fields | document_created: 2025-02-26T18:53:23.502Z; document_modified: 2025-02-26T18:53:23.502Z | Content extracted |
| D0044 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | Filename: 2026-10-16 | Content extracted |
| D0045 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | Filename: 2026-10-16 | Exact byte duplicate → D0044 |
| D0046 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | Filename: 2026-10-16 | Content extracted |
| D0047 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | Filename: 2026-10-16 | Content extracted |
| D0048 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-15 | Content extracted |
| D0049 | P24; October logging or platform diagnostic evidence (txt) | Not established by structured fields | Filename: 2026-10-15 | Content extracted |
| D0050 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-15 | Content extracted |
| D0051 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-15 | Content extracted |
| D0052 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-15 | Content extracted |
| D0053 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-15 | Content extracted |
| D0054 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-15 | Content extracted |
| D0055 | P24; October logging or platform diagnostic evidence (txt) | Not established by structured fields | Filename: 2026-10-15 | Content extracted |
| D0056 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-15 | Content extracted |
| D0057 | P24; October logging or platform diagnostic evidence (txt) | Not established by structured fields | Filename: 2026-10-15 | Content extracted |
| D0058 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-14 | Content extracted |
| D0059 | P24; October logging or platform diagnostic evidence (txt) | Not established by structured fields | Filename: 2026-10-14 | Content extracted |
| D0060 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-14 | Content extracted |
| D0061 | P24; October logging or platform diagnostic evidence (txt) | Not established by structured fields | Filename: 2026-10-14 | Content extracted |
| D0062 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-14 | Content extracted |
| D0063 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-14 | Content extracted |
| D0064 | P24; October logging or platform diagnostic evidence (txt) | sw-version: 11.2.12; logdb-version: 11.2.5; vmware_vcenter: vmware_vcenter-2.1.0; cloudconnector: cloudconnector-3.0.3; vm_series: vm_series-5.1.13; kubernetes: kubernetes-3.0.1; cloud_services: cloud_services-6.2.0-h2; dlp: dlp-5.0.4; Reviewed detail: VD001, VD002, VD003, VD004 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0065 | P24; October logging or platform diagnostic evidence (txt) | sw-version: 11.2.12; logdb-version: 11.2.5; vmware_vcenter: vmware_vcenter-2.1.0; cloudconnector: cloudconnector-3.0.3; vm_series: vm_series-5.1.13; kubernetes: kubernetes-3.0.1; cloud_services: cloud_services-6.1.0-h2; dlp: dlp-5.0.4; Reviewed detail: VD001, VD002, VD003, VD004 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0066 | P24; October logging or platform diagnostic evidence (txt) | Not established by structured fields | Filename: 2026-10-13 | Content extracted |
| D0067 | Unassigned source context; Technical source; no project inferred from filename alone (xml) | XML version=11.2.0; XML detail-version=11.2.12 | Filename: 2026-10-08 | Content extracted |
| D0068 | P24; October logging or platform diagnostic evidence (txt) | Not established by structured fields | Filename: 2026-10-13 | Content extracted |
| D0069 | Unassigned source context; Technical source; no project inferred from filename alone (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0070 | P24; October logging or platform diagnostic evidence (png) | Reviewed detail: VD028 | Filename: 2026-10-13 | Content extracted |
| D0071 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-13 | Content extracted |
| D0072 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-13 | Content extracted |
| D0073 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-13 | Content extracted |
| D0074 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-13 | Content extracted |
| D0075 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-13 | Content extracted |
| D0076 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-13 | Content extracted |
| D0077 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-13 | Content extracted |
| D0078 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-13 | Content extracted |
| D0079 | P24; October logging or platform diagnostic evidence (txt) | Not established by structured fields | Filename: 2026-10-13 | Content extracted |
| D0080 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-13 | Content extracted |
| D0081 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-13 | Content extracted |
| D0082 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-13 | Content extracted |
| D0083 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-08 | Content extracted |
| D0084 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-08 | Content extracted |
| D0085 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-08 | Content extracted |
| D0086 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-08 | Content extracted |
| D0087 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-08 | Content extracted |
| D0088 | Unassigned source context; Technical source; no project inferred from filename alone (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0089 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-08 | Content extracted |
| D0090 | P24; October logging or platform diagnostic evidence (txt) | Not established by structured fields | Filename: 2026-10-08 | Content extracted |
| D0091 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-08 | Content extracted |
| D0092 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-08 | Content extracted |
| D0093 | P24; October logging or platform diagnostic evidence (png) | Not established by structured fields | Filename: 2026-10-08 | Content extracted |
| D0094 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0095 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0096 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0097 | P24; October logging or platform diagnostic evidence (txt) | sw-version: 11.2.12; logdb-version: 11.2.5; vmware_vcenter: vmware_vcenter-2.1.0; cloudconnector: cloudconnector-3.0.3; vm_series: vm_series-5.1.13; kubernetes: kubernetes-3.0.1; cloud_services: cloud_services-6.2.0-h2; dlp: dlp-5.0.4; Reviewed detail: VD001, VD002, VD003 | Filename: 2026-10-08 | Content extracted |
| D0098 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0099 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0100 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0101 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0102 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0101 |
| D0103 | P22; Application/API network source (docx) | Not established by structured fields | document_created: 2026-09-30T07:15:00Z; document_modified: 2026-09-30T07:21:00Z | Content extracted |
| D0104 | P19; Six-site refresh/operations source (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0022 |
| D0105 | P19; Six-site refresh/operations source (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0023 |
| D0106 | Multiple; Career/change/weekly-update source (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0107 | Unassigned source context; Technical source; no project inferred from filename alone (mp4) | Not established by structured fields | Filename: 2025-07-22 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0108 | Training / operations; Technical training source (mp4) | Not established by structured fields | Filename: 2024-11-25 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0109 | Training / operations; Technical training source (mp4) | Not established by structured fields | Filename: 2025-05-23 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0110 | Training / operations; Technical training source (mp4) | Not established by structured fields | Filename: 2024-12-30 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0111 | Training / operations; Technical training source (docx) | Not established by structured fields | document_created: 2024-12-30T23:20:11.080Z; document_modified: 2024-12-30T23:20:11.080Z | Exact byte duplicate → D0037 |
| D0112 | Training / operations; Technical training source (mp4) | Not established by structured fields | Filename: 2025-08-27 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0113 | Training / operations; Technical training source (mp4) | Not established by structured fields | Filename: 2025-05-23, 2023-11-30 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0114 | Training / operations; Technical training source (mp4) | Not established by structured fields | Filename: 2025-08-15 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0115 | P22; Application/API network source (pdf) | Not established by structured fields | pdf_creationDate: D:20260717105523-07; pdf_modDate: D:20260717105523-07 | Exact byte duplicate → D0028 |
| D0116 | P22; Application/API network source (xml) | Not established by structured fields | Filename: 2026-08-03 | Exact byte duplicate → D0026 |
| D0117 | Training / operations; Technical training source (mp4) | Not established by structured fields | Filename: 2025-08-19 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0118 | P13; Intercompany VPN and routing source (xlsx) | Not established by structured fields | document_created: 2025-05-22T19:46:21Z; document_modified: 2025-08-14T16:03:22Z | Exact byte duplicate → D0039 |
| D0119 | Training / operations; Technical training source (docx) | Not established by structured fields | Filename: 2024-11-25; document_created: 2024-11-25T20:04:29.987Z; document_modified: 2024-11-25T20:04:29.987Z | Exact byte duplicate → D0040 |
| D0120 | P16; Regional firewall migration/source baseline (mp4) | Not established by structured fields | Filename: 2025-02-24 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0121 | P23; FortiSwitch configuration training (mp4) | Not established by structured fields | Filename: 2025-02-26, 2022-10-07 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0122 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | document_created: 2025-02-25T18:42:17.795Z; document_modified: 2025-02-25T18:42:17.795Z | Exact byte duplicate → D0042 |
| D0123 | P23; FortiSwitch configuration training (docx) | Not established by structured fields | document_created: 2025-02-26T18:53:23.502Z; document_modified: 2025-02-26T18:53:23.502Z | Exact byte duplicate → D0043 |
| D0124 | P16; Regional firewall migration/source baseline (mp4) | Not established by structured fields | Filename: 2025-02-28 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0125 | P16; Regional firewall migration/source baseline (mp4) | Not established by structured fields | Filename: 2025-03-12 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0126 | P16; Regional firewall migration/source baseline (mp4) | Not established by structured fields | Filename: 2024-12-16 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0127 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-02-05T21:04:52Z; document_modified: 2025-02-06T20:25:08Z | Content extracted |
| D0128 | Unassigned source context; Technical source; no project inferred from filename alone (xlsx) | Not established by structured fields | document_created: 2025-02-13T02:07:18Z; document_modified: 2025-02-13T02:08:53Z | Content extracted |
| D0129 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0130 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | document_created: 2025-03-03T16:19:03.405Z; document_modified: 2025-03-03T16:19:03.405Z | Content extracted |
| D0131 | P20; Container-platform rollout source (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0132 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0133 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | Filename: 2025-03-11; document_created: 2025-03-12T15:33:09.944Z; document_modified: 2025-03-12T15:33:09.944Z | Content extracted |
| D0134 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0135 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0136 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | Filename: 2025-03-11; document_created: 2025-03-12T15:41:17.143Z; document_modified: 2025-03-12T15:41:17.143Z | Content extracted |
| D0137 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | Filename: 2025-03-12; document_created: 2025-03-12T20:19:22.348Z; document_modified: 2025-03-12T20:19:22.348Z | Content extracted |
| D0138 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | Filename: 2024-12-16; document_created: 2024-12-17T19:15:19.700Z; document_modified: 2024-12-17T19:15:19.700Z | Content extracted |
| D0139 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0140 | P20; Container-platform rollout source (xlsx) | Not established by structured fields | document_created: 2024-10-11T16:51:52Z; document_modified: 2024-11-18T23:23:05Z | Content extracted |
| D0141 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-02-05T21:24:44Z; document_modified: 2025-02-06T19:54:00Z | Content extracted |
| D0142 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2024-12-03T19:35:41Z; document_modified: 2025-01-17T20:57:25Z | Content extracted |
| D0143 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0144 | Training / operations; Technical training source (mp4) | Not established by structured fields | Filename: 2025-08-15 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0145 | P16; Regional firewall migration/source baseline (log) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0146 | P16; Regional firewall migration/source baseline (log) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0147 | P16; Regional firewall migration/source baseline (log) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0148 | P21; Storage/application network source (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0149 | P16; Regional firewall migration/source baseline (vsdx) | Not established by structured fields | document_created: 2025-03-10T18:49:13Z; document_modified: 2025-07-04T01:09:21Z | Content extracted |
| D0150 | P20; Container-platform rollout source (txt) | Not established by structured fields | Filename: 2025-08-01 | Content extracted |
| D0151 | Training / operations; Technical training source (docx) | Not established by structured fields | document_created: 2025-08-15T21:57:13.199Z; document_modified: 2025-08-15T21:57:13.199Z | Content extracted |
| D0152 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-04-16T17:54:51Z; document_modified: 2026-09-08T20:59:14Z | Content extracted |
| D0153 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-08-26T20:19:10Z; document_modified: 2026-02-10T18:07:28Z | Content extracted |
| D0154 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0155 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-04-25T15:45:54Z; document_modified: 2025-05-15T16:19:42Z | Content extracted |
| D0156 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-01-17T21:01:38Z; document_modified: 2025-05-13T22:03:38Z | Content extracted |
| D0157 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-03-25T19:03:06Z; document_modified: 2025-03-25T19:03:42Z | Content extracted |
| D0158 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0159 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0160 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | document_created: 2025-05-01T19:01:00Z; document_modified: 2025-05-07T22:21:00Z | Content extracted |
| D0161 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | document_created: 2025-05-13T17:21:00Z; document_modified: 2025-06-24T19:39:00Z | Content extracted |
| D0162 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | document_created: 2025-05-13T17:21:00Z; document_modified: 2025-06-19T17:15:00Z | Content extracted |
| D0163 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0164 | P16; Regional firewall migration/source baseline (mp4) | Not established by structured fields | Filename: 2025-02-28 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0165 | P16; Regional firewall migration/source baseline (mp4) | Not established by structured fields | Filename: 2025-03-12 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0166 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-02-05T21:24:44Z; document_modified: 2025-02-06T19:54:00Z | Exact byte duplicate → D0141 |
| D0167 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-02-05T21:04:52Z; document_modified: 2025-02-06T20:25:08Z | Exact byte duplicate → D0127 |
| D0168 | Unassigned source context; Technical source; no project inferred from filename alone (xlsx) | Not established by structured fields | document_created: 2025-02-13T02:07:18Z; document_modified: 2025-02-13T02:08:53Z | Exact byte duplicate → D0128 |
| D0169 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-02-26T22:34:11Z; document_modified: 2025-02-26T22:42:27Z | Content extracted |
| D0170 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0129 |
| D0171 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | document_created: 2025-03-03T16:19:03.405Z; document_modified: 2025-03-03T16:19:03.405Z | Exact byte duplicate → D0130 |
| D0172 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-02-26T22:34:11Z; document_modified: 2025-03-05T17:37:42Z | Content extracted |
| D0173 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0132 |
| D0174 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0134 |
| D0175 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0135 |
| D0176 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | Filename: 2025-03-11; document_created: 2025-03-12T15:33:09.944Z; document_modified: 2025-03-12T15:33:09.944Z | Exact byte duplicate → D0133 |
| D0177 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | Filename: 2025-03-12; document_created: 2025-03-12T20:19:22.348Z; document_modified: 2025-03-12T20:19:22.348Z | Exact byte duplicate → D0137 |
| D0178 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | Filename: 2025-03-11; document_created: 2025-03-12T15:41:17.143Z; document_modified: 2025-03-12T15:41:17.143Z | Exact byte duplicate → D0136 |
| D0179 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0139 |
| D0180 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0158 |
| D0181 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-03-25T19:03:06Z; document_modified: 2025-03-25T19:03:42Z | Exact byte duplicate → D0157 |
| D0182 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0154 |
| D0183 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-01-17T21:01:38Z; document_modified: 2025-05-13T22:03:38Z | Exact byte duplicate → D0156 |
| D0184 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-04-25T15:45:54Z; document_modified: 2025-05-15T16:19:42Z | Exact byte duplicate → D0155 |
| D0185 | P21; Storage/application network source (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0148 |
| D0186 | P16; Regional firewall migration/source baseline (vsdx) | Not established by structured fields | document_created: 2025-03-10T18:49:13Z; document_modified: 2025-07-04T01:09:21Z | Exact byte duplicate → D0149 |
| D0187 | P16; Regional firewall migration/source baseline (mp4) | Not established by structured fields | Filename: 2024-12-16 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0188 | Training / operations; Technical training source (mp4) | Not established by structured fields | Filename: 2025-08-15 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0189 | Training / operations; Technical training source (docx) | Not established by structured fields | document_created: 2025-08-15T21:57:13.199Z; document_modified: 2025-08-15T21:57:13.199Z | Exact byte duplicate → D0151 |
| D0190 | P20; Container-platform rollout source (txt) | Not established by structured fields | Filename: 2025-08-01 | Exact byte duplicate → D0150 |
| D0191 | P16; Regional firewall migration/source baseline (log) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0145 |
| D0192 | P16; Regional firewall migration/source baseline (log) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0147 |
| D0193 | P16; Regional firewall migration/source baseline (log) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0146 |
| D0194 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-08-26T20:19:10Z; document_modified: 2026-02-10T18:07:28Z | Exact byte duplicate → D0153 |
| D0195 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-04-16T17:54:51Z; document_modified: 2026-09-08T20:59:14Z | Exact byte duplicate → D0152 |
| D0196 | P20; Container-platform rollout source (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0131 |
| D0197 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2024-12-03T19:35:41Z; document_modified: 2025-01-17T20:57:25Z | Exact byte duplicate → D0142 |
| D0198 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | Filename: 2024-12-16; document_created: 2024-12-17T19:15:19.700Z; document_modified: 2024-12-17T19:15:19.700Z | Exact byte duplicate → D0138 |
| D0199 | P20; Container-platform rollout source (xlsx) | Not established by structured fields | document_created: 2024-10-11T16:51:52Z; document_modified: 2025-01-29T16:23:28Z | Content extracted |
| D0200 | P20; Container-platform rollout source (xlsx) | Not established by structured fields | document_created: 2024-10-11T16:51:52Z; document_modified: 2024-11-18T23:23:05Z | Exact byte duplicate → D0140 |
| D0201 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | document_created: 2025-05-13T17:21:00Z; document_modified: 2025-06-24T19:39:00Z | Exact byte duplicate → D0161 |
| D0202 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | document_created: 2025-05-01T19:01:00Z; document_modified: 2025-05-07T22:21:00Z | Exact byte duplicate → D0160 |
| D0203 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | document_created: 2025-05-13T17:21:00Z; document_modified: 2025-06-19T17:15:00Z | Exact byte duplicate → D0162 |
| D0204 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0159 |
| D0205 | P16; Regional firewall migration/source baseline (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0163 |
| D0206 | P19; Six-site refresh/operations source (mp4) | Not established by structured fields | Filename: 2024-12-04 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0207 | P19; Six-site refresh/operations source (pdf) | Not established by structured fields | pdf_creationDate: D:20241025082522-07; pdf_modDate: D:20250120163535-05 | Content extracted |
| D0208 | P19; Six-site refresh/operations source (xlsx) | Reviewed detail: VD014 | document_created: 2025-01-16T13:06:34Z; document_modified: 2025-01-16T13:06:34Z | Content extracted |
| D0209 | P19; Six-site refresh/operations source (xlsx) | Reviewed detail: VD014 | document_created: 2025-01-06T15:50:38Z; document_modified: 2025-01-06T15:54:27Z | Content extracted |
| D0210 | P19; Six-site refresh/operations source (xlsx) | Reviewed detail: VD014 | document_created: 2025-01-06T15:42:35Z; document_modified: 2025-01-06T15:50:33Z | Content extracted |
| D0211 | P19; Six-site refresh/operations source (config) | version 17.5; Reviewed detail: VD013 | Filename: 2024-03-14; Last configuration change at 10:31:24 EST Thu Jan 18 2024; NVRAM config last updated at 10:31:26 EST Thu Jan 18 2024 | Content extracted |
| D0212 | P19; Six-site refresh/operations source (plain-text notes) | Reviewed detail: VD024 | Filename: 2025-08-06 | Content extracted |
| D0213 | P19; Six-site refresh/operations source (pdf) | Not established by structured fields | pdf_creationDate: D:20250806112027-05; pdf_modDate: D:20250806112027-05 | Content extracted |
| D0214 | P19; Six-site refresh/operations source (pdf) | Not established by structured fields | pdf_creationDate: D:20250806112154-05; pdf_modDate: D:20250806112154-05 | Content extracted |
| D0215 | P19; Six-site refresh/operations source (docx) | Reviewed detail: VD030 | document_created: 2026-08-14T16:26:00Z; document_modified: 2026-08-14T16:28:00Z | Content extracted |
| D0216 | P19; Six-site refresh/operations source (docx) | Not established by structured fields | document_created: 2026-08-14T16:29:00Z; document_modified: 2026-08-14T16:29:00Z | Content extracted |
| D0217 | P19; Six-site refresh/operations source (docx) | Not established by structured fields | document_created: 2026-08-14T16:29:00Z; document_modified: 2026-08-14T16:30:00Z | Content extracted |
| D0218 | P19; Six-site refresh/operations source (docx) | Not established by structured fields | document_created: 2024-12-06T17:50:15.784Z; document_modified: 2024-12-06T17:50:15.784Z | Content extracted |
| D0219 | P18; Two-site firewall replacement source (docx) | Not established by structured fields | document_created: 2026-09-24T21:31:00Z; document_modified: 2026-09-24T21:32:00Z | Content extracted |
| D0220 | P18; Two-site firewall replacement source (vsdx) | Not established by structured fields | document_created: 2025-10-01T15:55:51Z; document_modified: 2025-10-01T16:35:05Z | Content extracted |
| D0221 | P18; Two-site firewall replacement source (wri) | Reviewed detail: VD015 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0222 | P18; Two-site firewall replacement source (vsdx) | Not established by structured fields | document_created: 2025-10-01T15:55:51Z; document_modified: 2025-10-29T20:44:24Z | Content extracted |
| D0223 | P18; Two-site firewall replacement source (vsdx) | Not established by structured fields | document_created: 2025-10-01T15:55:51Z; document_modified: 2025-10-01T17:51:08Z | Content extracted |
| D0224 | P18; Two-site firewall replacement source (wri) | Reviewed detail: VD016, VD017 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0225 | P17; Application networking lab/training source (docx) | Reviewed detail: VD023 | document_created: 2026-09-24T21:01:00Z; document_modified: 2026-09-24T21:03:00Z | Content extracted |
| D0226 | P17; Application networking lab/training source (docx) | Not established by structured fields | document_created: 2025-03-25T22:34:00Z; document_modified: 2025-04-01T22:21:00Z | Content extracted |
| D0227 | P17; Application networking lab/training source (docx) | Not established by structured fields | document_created: 2025-02-18T16:35:00Z; document_modified: 2025-04-01T23:28:00Z | Content extracted |
| D0228 | P17; Application networking lab/training source (docx) | Not established by structured fields | document_created: 2025-03-19T17:45:00Z; document_modified: 2025-03-25T22:42:00Z | Content extracted |
| D0229 | P17; Application networking lab/training source (docx) | Not established by structured fields | document_created: 2024-10-28T21:12:00Z; document_modified: 2024-10-28T21:12:00Z | Content extracted |
| D0230 | P17; Application networking lab/training source (docx) | Not established by structured fields | document_created: 2025-03-20T19:46:00Z; document_modified: 2025-04-02T19:12:00Z | Content extracted |
| D0231 | P17; Application networking lab/training source (docx) | Not established by structured fields | document_created: 2025-03-20T19:31:00Z; document_modified: 2025-04-01T22:24:00Z | Content extracted |
| D0232 | P17; Application networking lab/training source (vsdx) | Reviewed detail: VD018 | document_created: 2025-03-12T13:47:59Z; document_modified: 2025-03-18T15:50:16Z | Content extracted |
| D0233 | P17; Application networking lab/training source (vsdx) | Reviewed detail: VD018 | document_created: 2024-07-11T20:21:02Z; document_modified: 2025-02-18T15:11:01Z | Content extracted |
| D0234 | P17; Application networking lab/training source (docx) | Not established by structured fields | document_created: 2025-03-07T00:16:00Z; document_modified: 2025-03-25T22:43:00Z | Content extracted |
| D0235 | P17; Application networking lab/training source (vsdx) | Not established by structured fields | document_created: 2025-03-10T18:17:59Z; document_modified: 2025-03-25T22:47:24Z | Content extracted |
| D0236 | P17; Application networking lab/training source (xlsx) | Not established by structured fields | document_created: 2025-02-27T21:56:47Z; document_modified: 2025-04-02T17:38:27Z | Content extracted |
| D0237 | P17; Application networking lab/training source (vsdx) | Not established by structured fields | document_created: 2025-03-10T18:49:13Z; document_modified: 2025-03-25T22:58:37Z | Content extracted |
| D0238 | P16; Regional firewall migration/source baseline (mp4) | Not established by structured fields | Filename: 2025-02-24 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0239 | P16; Regional firewall migration/source baseline (mp4) | Not established by structured fields | Filename: 2025-02-18 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0240 | P16; Regional firewall migration/source baseline (xlsx) | Not established by structured fields | document_created: 2025-11-03T17:08:21Z; document_modified: 2026-02-10T18:06:50Z | Content extracted |
| D0241 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | document_created: 2025-05-01T20:34:00Z; document_modified: 2025-05-01T20:34:00Z | Content extracted |
| D0242 | P16; Regional firewall migration/source baseline (docx) | Not established by structured fields | document_created: 2025-02-25T18:42:17.795Z; document_modified: 2025-02-25T18:42:17.795Z | Exact byte duplicate → D0042 |
| D0243 | P15; VPN authentication migration evidence (pcapng) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Packet capture indexed; payload not analyzed for this version/date audit |
| D0244 | P15; VPN authentication migration evidence (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0245 | P15; VPN authentication migration evidence (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0246 | P15; VPN authentication migration evidence (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0247 | P15; VPN authentication migration evidence (xml) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0248 | P15; VPN authentication migration evidence (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0249 | P15; VPN authentication migration evidence (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0250 | P15; VPN authentication migration evidence (zip) | Reviewed detail: VD021 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0251 | P13; Intercompany VPN and routing source (xlsx) | Not established by structured fields | document_modified: 2025-05-20T20:06:16Z | Content extracted |
| D0252 | P14; Panorama cleanup configuration/policy source (mp4) | Not established by structured fields | Filename: 2025-01-15 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0253 | P13; Intercompany VPN and routing source (mp4) | Not established by structured fields | Filename: 2025-07-22 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0254 | P13; Intercompany VPN and routing source (mp4) | Not established by structured fields | Filename: 2025-05-20 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0255 | P14; Panorama cleanup configuration/policy source (docx) | Not established by structured fields | document_created: 2025-01-22T18:24:03.269Z; document_modified: 2025-01-22T18:24:03.269Z | Content extracted |
| D0256 | P13; Intercompany VPN and routing source (docx) | Not established by structured fields | document_created: 2025-05-20T20:22:49.159Z; document_modified: 2025-05-20T20:22:49.159Z | Content extracted |
| D0257 | P13; Intercompany VPN and routing source (docx) | Not established by structured fields | document_created: 2025-07-23T16:31:55.429Z; document_modified: 2025-07-23T16:31:55.429Z | Content extracted |
| D0258 | P14; Panorama cleanup configuration/policy source (docx) | Not established by structured fields | document_created: 2026-08-03T18:45:00Z; document_modified: 2026-08-03T19:08:00Z | Content extracted |
| D0259 | P14; Panorama cleanup configuration/policy source (docx) | Not established by structured fields | document_created: 2026-07-27T19:19:00Z; document_modified: 2026-07-27T22:34:00Z | Content extracted |
| D0260 | P14; Panorama cleanup configuration/policy source (docx) | Not established by structured fields | document_created: 2025-03-14T16:17:00Z; document_modified: 2025-06-02T18:01:00Z | Content extracted |
| D0261 | P14 / P41; Hosted-firewall migration/cleanup source (xlsx) | Not established by structured fields | document_created: 2025-09-11T15:36:53Z; document_modified: 2025-09-11T15:36:53Z | Content extracted |
| D0262 | Unassigned source context; Technical source; no project inferred from filename alone (xlsx) | Not established by structured fields | Filename: 2026-02-10; document_created: 2026-01-29T05:08:29Z; document_modified: 2026-02-10T18:07:36Z | Content extracted |
| D0263 | P14 / P41; Hosted-firewall migration/cleanup source (xlsx) | Not established by structured fields | document_created: 2025-09-11T15:37:11Z; document_modified: 2025-09-11T17:53:46Z | Content extracted |
| D0264 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-08-18; document_created: 2025-08-18T18:19:32Z; document_modified: 2025-08-18T18:22:08Z | Content extracted |
| D0265 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2026-02-03; document_created: 2026-02-03T15:36:23Z; document_modified: 2026-02-03T18:41:20Z | Content extracted |
| D0266 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-08-11; document_created: 2025-08-12T15:44:34Z; document_modified: 2025-08-12T15:58:50Z | Content extracted |
| D0267 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-08-18; document_created: 2025-08-14T19:06:56Z; document_modified: 2025-08-18T17:30:27Z | Content extracted |
| D0268 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-08-04; document_created: 2025-08-12T15:43:16Z; document_modified: 2025-08-12T15:58:53Z | Content extracted |
| D0269 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | document_created: 2025-01-27T10:23:07-08:00; document_modified: 2025-01-27T10:23:07-08:00 | Content extracted |
| D0270 | Unassigned source context; Technical source; no project inferred from filename alone (txt) | Not established by structured fields | Filename: 2025-04-17 | Content extracted |
| D0271 | P14 / P41; Hosted-firewall migration/cleanup source (png) | Reviewed detail: VD026 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0272 | P14 / P41; Hosted-firewall migration/cleanup source (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0273 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0274 | P14; Panorama cleanup configuration/policy source (csv) | Not established by structured fields | Filename: 2025-03-17 | Content extracted |
| D0275 | P14 / P41; Hosted-firewall migration/cleanup source (csv) | Not established by structured fields | Filename: 2025-03-17 | Content extracted |
| D0276 | P14; Panorama cleanup configuration/policy source (csv) | Not established by structured fields | Filename: 2025-03-17 | Content extracted |
| D0277 | P14 / P41; Hosted-firewall migration/cleanup source (csv) | Not established by structured fields | Filename: 2025-03-17 | Content extracted |
| D0278 | P14 / P41; Hosted-firewall migration/cleanup source (csv) | Not established by structured fields | Filename: 2025-03-17 | Content extracted |
| D0279 | P14 / P41; Hosted-firewall migration/cleanup source (xml) | XML version=11.1.0; XML detail-version=11.1.5 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0280 | P14 / P41; Hosted-firewall migration/cleanup source (xml) | XML version=11.1.0; XML detail-version=11.1.5 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0281 | P14 / P41; Hosted-firewall migration/cleanup source (xml) | XML version=11.1.0; XML detail-version=11.1.5 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0282 | P14 / P41; Hosted-firewall migration/cleanup source (xml) | XML version=11.1.0; XML detail-version=11.1.5 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0283 | P14 / P41; Hosted-firewall migration/cleanup source (xml) | XML version=11.1.0; XML detail-version=11.1.5 | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0279 |
| D0284 | P14; Panorama cleanup configuration/policy source (xml) | XML version=11.1.0; XML detail-version=11.1.5 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0285 | P14 / P41; Hosted-firewall migration/cleanup source (csv) | Reviewed detail: VD022 | Filename: 2025-01-22 | Content extracted |
| D0286 | Unassigned source context; Technical source; no project inferred from filename alone (xml) | XML version=11.1.0; XML detail-version=11.1.5 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0287 | P14; Panorama cleanup configuration/policy source (xml) | XML version=11.1.0; XML detail-version=11.1.5 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0288 | P14 / P41; Hosted-firewall migration/cleanup source (xml) | XML version=11.1.0; XML detail-version=11.1.5 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0289 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.6 | Filename: 2025-04-21 | Content extracted |
| D0290 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.5 | Filename: 2025-03-03 | Content extracted |
| D0291 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.6 | Filename: 2025-04-21 | Content extracted |
| D0292 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.6 | Filename: 2025-04-21 | Content extracted |
| D0293 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.6 | Filename: 2025-04-14 | Content extracted |
| D0294 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.6 | Filename: 2025-04-07 | Content extracted |
| D0295 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.6 | Filename: 2025-04-14 | Content extracted |
| D0296 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.6 | Filename: 2025-04-07 | Exact byte duplicate → D0294 |
| D0297 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.6 | Filename: 2025-03-17 | Content extracted |
| D0298 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.6 | Filename: 2025-03-24 | Content extracted |
| D0299 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.5 | Filename: 2025-03-03 | Content extracted |
| D0300 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | document_created: 2025-01-27T10:23:07-08:00; document_modified: 2025-01-27T10:23:07-08:00 | Exact byte duplicate → D0269 |
| D0301 | P14 / P41; Hosted-firewall migration/cleanup source (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0272 |
| D0302 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0273 |
| D0303 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.5 | Filename: 2025-03-03 | Content extracted |
| D0304 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.5 | Filename: 2025-03-03 | Content extracted |
| D0305 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.5 | Filename: 2025-03-03 | Content extracted |
| D0306 | P14 / P41; Hosted-firewall migration/cleanup source (png) | Reviewed detail: VD026 | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0271 |
| D0307 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.5 | Filename: 2025-03-03 | Content extracted |
| D0308 | Unassigned source context; Technical source; no project inferred from filename alone (txt) | Not established by structured fields | Filename: 2025-04-17 | Exact byte duplicate → D0270 |
| D0309 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-06-30 | Content extracted |
| D0310 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-06-23 | Content extracted |
| D0311 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-06-30 | Content extracted |
| D0312 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-06-23 | Content extracted |
| D0313 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-06-16 | Content extracted |
| D0314 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-06-09 | Content extracted |
| D0315 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-06-02 | Content extracted |
| D0316 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-06-02 | Content extracted |
| D0317 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-05-27 | Content extracted |
| D0318 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-05-27 | Content extracted |
| D0319 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-05-19 | Content extracted |
| D0320 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-05-19 | Content extracted |
| D0321 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-05-12 | Content extracted |
| D0322 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-05-12 | Content extracted |
| D0323 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.6 | Filename: 2025-04-28 | Content extracted |
| D0324 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.6 | Filename: 2025-04-28 | Content extracted |
| D0325 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-05-05 | Content extracted |
| D0326 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-05-05 | Content extracted |
| D0327 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-08-11 | Content extracted |
| D0328 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-08-04 | Content extracted |
| D0329 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-08-04 | Content extracted |
| D0330 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-08-11 | Content extracted |
| D0331 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-07-29 | Content extracted |
| D0332 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-08-04 | Content extracted |
| D0333 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-07-29 | Content extracted |
| D0334 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-07-29 | Content extracted |
| D0335 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-07-21 | Content extracted |
| D0336 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-07-21 | Content extracted |
| D0337 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-07-14 | Content extracted |
| D0338 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-07-14 | Content extracted |
| D0339 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-07-07 | Content extracted |
| D0340 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-07-14 | Content extracted |
| D0341 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.1.0; XML detail-version=11.1.9 | Filename: 2025-07-07 | Content extracted |
| D0342 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-08-18; document_created: 2025-08-14T19:06:56Z; document_modified: 2025-08-18T17:30:27Z | Exact byte duplicate → D0267 |
| D0343 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-08-18; document_created: 2025-08-18T18:19:32Z; document_modified: 2025-08-18T18:22:08Z | Exact byte duplicate → D0264 |
| D0344 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2026-02-03; document_created: 2026-02-03T15:36:23Z; document_modified: 2026-02-03T18:41:20Z | Exact byte duplicate → D0265 |
| D0345 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-08-04; document_created: 2025-08-12T15:43:16Z; document_modified: 2025-08-12T15:58:53Z | Exact byte duplicate → D0268 |
| D0346 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-08-11; document_created: 2025-08-12T15:44:34Z; document_modified: 2025-08-12T15:58:50Z | Exact byte duplicate → D0266 |
| D0347 | P14; Panorama cleanup configuration/policy source (csv) | Not established by structured fields | Filename: 2025-11-10 | Content extracted |
| D0348 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-11-10; document_created: 2025-11-10T18:59:08Z; document_modified: 2025-11-10T21:28:27Z | Content extracted |
| D0349 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-11-10; document_created: 2025-11-10T17:43:24Z; document_modified: 2025-11-10T17:58:48Z | Content extracted |
| D0350 | P14; Panorama cleanup configuration/policy source (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0351 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-11-10; document_created: 2025-11-10T18:02:20Z; document_modified: 2025-11-10T18:06:27Z | Content extracted |
| D0352 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-11-12; document_created: 2025-11-12T17:24:54Z; document_modified: 2025-11-12T17:25:08Z | Content extracted |
| D0353 | P14; Panorama cleanup configuration/policy source (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0354 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-11-12; document_created: 2025-11-12T17:31:49Z; document_modified: 2025-11-12T17:32:04Z | Content extracted |
| D0355 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-11-12; document_created: 2025-11-12T17:20:07Z; document_modified: 2025-11-12T17:22:53Z | Content extracted |
| D0356 | P14; Panorama cleanup configuration/policy source (csv) | Not established by structured fields | Filename: 2025-11-12 | Content extracted |
| D0357 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-11-10; document_created: 2025-11-10T18:08:47Z; document_modified: 2025-11-10T21:24:11Z | Content extracted |
| D0358 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-11-12; document_created: 2025-11-12T17:33:34Z; document_modified: 2025-11-12T17:34:34Z | Content extracted |
| D0359 | P14; Panorama cleanup configuration/policy source (xlsx) | Not established by structured fields | Filename: 2025-11-12; document_created: 2025-11-12T17:38:38Z; document_modified: 2025-11-12T17:38:38Z | Content extracted |
| D0360 | P14; Panorama cleanup configuration/policy source (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0361 | P14; Panorama cleanup configuration/policy source (csv) | Not established by structured fields | Filename: 2025-11-10 | Content extracted |
| D0362 | Unassigned source context; Technical source; no project inferred from filename alone (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0363 | Unassigned source context; Technical source; no project inferred from filename alone (txt) | Not established by structured fields | Filename: 2026-09-23 | Content extracted |
| D0364 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0365 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0366 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0367 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0368 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0369 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0367 |
| D0370 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0371 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0372 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0373 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0374 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0375 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0376 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0377 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0378 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0379 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0380 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0381 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0382 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0381 |
| D0383 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0377 |
| D0384 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0385 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0386 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0387 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0388 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0389 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0373 |
| D0390 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0388 |
| D0391 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0373 |
| D0392 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0388 |
| D0393 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0373 |
| D0394 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0371 |
| D0395 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0375 |
| D0396 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0378 |
| D0397 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0372 |
| D0398 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0376 |
| D0399 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0374 |
| D0400 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0379 |
| D0401 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0377 |
| D0402 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0380 |
| D0403 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0381 |
| D0404 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0377 |
| D0405 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0381 |
| D0406 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0370 |
| D0407 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0368 |
| D0408 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0367 |
| D0409 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0367 |
| D0410 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0366 |
| D0411 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0388 |
| D0412 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0384 |
| D0413 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0387 |
| D0414 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0386 |
| D0415 | P40; Decommissioning dependency-search evidence (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0385 |
| D0416 | Unassigned source context; Technical source; no project inferred from filename alone (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0417 | Unassigned source context; Technical source; no project inferred from filename alone (txt) | Not established by structured fields | Filename: 2026-09-23 | Content extracted |
| D0418 | P14 / P41; Hosted-firewall migration/cleanup source (xlsx) | Not established by structured fields | document_created: 2025-08-28T15:46:49Z; document_modified: 2025-08-29T15:54:25Z | Content extracted |
| D0419 | P14 / P41; Hosted-firewall migration/cleanup source (docx) | Not established by structured fields | document_created: 2025-08-28T23:26:00Z; document_modified: 2025-09-02T21:35:00Z | Content extracted |
| D0420 | Unassigned source context; Technical source; no project inferred from filename alone (mp4) | Not established by structured fields | Filename: 2025-12-15 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0421 | Unassigned source context; Technical source; no project inferred from filename alone (mp4) | Not established by structured fields | Filename: 2026-02-18 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0422 | Unassigned source context; Technical source; no project inferred from filename alone (mp4) | Not established by structured fields | Filename: 2025-12-19 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0423 | P05 / P06; Prisma browser/access migration source (mp4) | Not established by structured fields | Filename: 2025-12-17 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0424 | Unassigned source context; Technical source; no project inferred from filename alone (mp4) | Not established by structured fields | Filename: 2026-02-18 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0425 | Unassigned source context; Technical source; no project inferred from filename alone (mp4) | Not established by structured fields | Filename: 2025-12-17 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0426 | Unassigned source context; Technical source; no project inferred from filename alone (mp4) | Not established by structured fields | Filename: 2025-12-17 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0427 | Unassigned source context; Technical source; no project inferred from filename alone (xml) | XML version=11.2.0; XML detail-version=11.2.10 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0428 | Unassigned source context; Technical source; no project inferred from filename alone (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0429 | Unassigned source context; Technical source; no project inferred from filename alone (xml) | XML version=11.2.0; XML detail-version=11.2.10 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0430 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML version=11.2.0; XML detail-version=11.2.10 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0431 | Unassigned source context; Technical source; no project inferred from filename alone (csv) | Not established by structured fields | Filename: 2026-07-14 | Content extracted |
| D0432 | P14; Panorama cleanup configuration/policy source (extensionless configuration/notes) | XML version=11.2.0; XML detail-version=11.2.10 | Filename: 2026-07-14 | Content extracted |
| D0433 | Unassigned source context; Technical source; no project inferred from filename alone (xml) | XML version=11.2.0; XML detail-version=11.2.10 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0434 | Unassigned source context; Technical source; no project inferred from filename alone (xml) | XML version=11.1.0; XML detail-version=11.1.13 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0435 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML version=11.2.0; XML detail-version=11.2.10 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0436 | Unassigned source context; Technical source; no project inferred from filename alone (csv) | Not established by structured fields | Filename: 2026-07-14, 2021-04-07 | Content extracted |
| D0437 | Unassigned source context; Technical source; no project inferred from filename alone (xml) | XML version=11.1.0; XML detail-version=11.1.13 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0438 | Unassigned source context; Technical source; no project inferred from filename alone (csv) | Not established by structured fields | Filename: 2026-07-14 | Content extracted |
| D0439 | Unassigned source context; Technical source; no project inferred from filename alone (csv) | Not established by structured fields | Filename: 2026-07-14 | Content extracted |
| D0440 | Unassigned source context; Technical source; no project inferred from filename alone (csv) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Exact byte duplicate → D0438 |
| D0441 | P39; PAN-OS release comparison (docx) | Not established by structured fields | Filename: 2010-11-02; document_created: 2026-01-15T22:34:00Z; document_modified: 2026-01-15T22:42:00Z | Content extracted |
| D0442 | Unassigned source context; Technical source; no project inferred from filename alone (xlsx) | Not established by structured fields | document_created: 2026-08-21T19:45:59Z; document_modified: 2026-08-21T19:57:44Z | Content extracted |
| D0443 | Unassigned source context; Technical source; no project inferred from filename alone (xlsx) | Not established by structured fields | document_created: 2026-08-21T20:17:42Z; document_modified: 2026-08-21T21:40:42Z | Content extracted |
| D0444 | P14; Panorama cleanup configuration/policy source (docx) | Not established by structured fields | document_created: 2026-08-03T18:45:00Z; document_modified: 2026-08-03T19:08:00Z | Exact byte duplicate → D0258 |
| D0445 | P14; Panorama cleanup configuration/policy source (docx) | Not established by structured fields | document_created: 2026-07-27T19:19:00Z; document_modified: 2026-07-27T22:34:00Z | Exact byte duplicate → D0259 |
| D0446 | P05 / P06; Prisma browser/access migration source (mp4) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0447 | P05 / P06; Prisma browser/access migration source (mp4) | Not established by structured fields | Filename: 2026-06-10 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0448 | P05 / P06; Prisma browser/access migration source (txt) | Not established by structured fields | Filename: 2026-05-28 | Content extracted |
| D0449 | P05 / P06; Prisma browser/access migration source (txt) | Not established by structured fields | Filename: 2026-05-29 | Content extracted |
| D0450 | P05 / P06; Prisma browser/access migration source (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0451 | P05 / P06; Prisma browser/access migration source (xlsx) | Not established by structured fields | document_created: 2026-05-28T20:09:06Z; document_modified: 2026-05-29T15:01:42Z | Content extracted |
| D0452 | P05 / P06; Prisma browser/access migration source (docx) | Not established by structured fields | document_created: 2026-07-16T22:49:00Z; document_modified: 2026-08-03T17:12:00Z | Content extracted |
| D0453 | P05 / P06; Prisma browser/access migration source (docx) | Not established by structured fields | Filename: 2026-06-10; document_created: 2026-06-10T19:03:25.745Z; document_modified: 2026-06-10T19:03:25.745Z | Content extracted |
| D0454 | P05 / P06; Prisma browser/access migration source (docx) | Not established by structured fields | document_created: 2026-06-04T20:54:00Z; document_modified: 2026-06-04T21:37:00Z | Content extracted |
| D0455 | P01 / P02; Firewall hardware migration/import evidence (xlsx) | Not established by structured fields | document_created: 2026-05-06T21:29:34Z; document_modified: 2026-09-02T17:06:16Z | Content extracted |
| D0456 | P27; Authored firewall training/knowledge-base source (mp4) | Not established by structured fields | Filename: 2025-10-10 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0457 | Unassigned source context; Technical source; no project inferred from filename alone (mp4) | Not established by structured fields | Filename: 2026-07-02, 2023-11-13 | Filename/date indexed; recording not replayed or retranscribed in this audit |
| D0458 | P27; Authored firewall training/knowledge-base source (docx) | Reviewed detail: VD029 | document_created: 2025-12-09T21:16:00Z; document_modified: 2025-12-16T19:43:00Z | Content extracted |
| D0459 | P02 / P39; Panorama reconnection knowledge base (docx) | Not established by structured fields | document_created: 2026-07-02T18:27:00Z; document_modified: 2026-07-08T16:30:00Z | Content extracted |
| D0460 | P27; Authored firewall training/knowledge-base source (docx) | Not established by structured fields | document_created: 2025-07-08T20:29:00Z; document_modified: 2025-08-07T22:17:00Z | Content extracted |
| D0461 | P27; Authored firewall training/knowledge-base source (docx) | Not established by structured fields | document_created: 2025-10-08T23:32:00Z; document_modified: 2025-12-09T23:36:00Z | Content extracted |
| D0462 | P27; Authored firewall training/knowledge-base source (pdf) | Not established by structured fields | pdf_creationDate: D:20251209153603-08; pdf_modDate: D:20251209153603-08 | Content extracted |
| D0463 | P27; Authored firewall training/knowledge-base source (pdf) | Reviewed detail: VD029 | pdf_creationDate: D:20251209131827-08; pdf_modDate: D:20251209131827-08 | Content extracted |
| D0464 | P27; Authored firewall training/knowledge-base source (docx) | Not established by structured fields | document_created: 2025-08-12T17:22:00Z; document_modified: 2025-10-08T19:35:00Z | Content extracted |
| D0465 | Unassigned source context; Technical source; no project inferred from filename alone (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0466 | Unassigned source context; Technical source; no project inferred from filename alone (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0467 | Unassigned source context; Technical source; no project inferred from filename alone (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0468 | Unassigned source context; Technical source; no project inferred from filename alone (txt) | Not established by structured fields | Filename: 2026-09-17 | Content extracted |
| D0469 | P04; Out-of-band management design/reference source (vsdx) | Reviewed detail: VD025 | document_created: 2026-08-27T22:35:33Z; document_modified: 2026-09-02T17:05:32Z | Content extracted |
| D0470 | P04; Out-of-band management design/reference source (xlsx) | Reviewed detail: VD025 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0471 | P04; Out-of-band management design/reference source (xlsx) | Not established by structured fields | document_created: 2014-08-02T02:57:25Z; document_modified: 2026-09-17T21:20:15Z | Content extracted |
| D0472 | P04; Out-of-band management design/reference source (pdf) | Not established by structured fields | Filename: 2026-09-15; pdf_creationDate: D:20260915204005Z; pdf_modDate: D:20260915204106Z00 | Content extracted |
| D0473 | P04; Out-of-band management design/reference source (pdf) | Not established by structured fields | Filename: 2026-09-15; pdf_creationDate: D:20260915194207Z00; pdf_modDate: D:20260915194230Z00 | Content extracted |
| D0474 | P04; Out-of-band management design/reference source (xlsx) | Not established by structured fields | document_created: 2014-08-02T02:57:25Z; document_modified: 2026-09-17T21:14:10Z | Content extracted |
| D0475 | Unassigned source context; Technical source; no project inferred from filename alone (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0476 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0477 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0478 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0479 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0480 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0481 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0482 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0483 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0484 | P04; Out-of-band management design/reference source (config) | version 10.3(6) Bios:version 05.46 ; Reviewed detail: VD007 | Filename: 2026-09-01; Running configuration last done at: Thu Aug 27 15:42:31 2026; Time: Tue Sep  1 04:36:45 2026 | Content extracted |
| D0485 | P04; Out-of-band management design/reference source (config) | version 10.3(6) Bios:version 05.46 ; Reviewed detail: VD007 | Filename: 2026-09-01; Running configuration last done at: Thu Aug 27 15:45:48 2026; Time: Tue Sep  1 04:38:58 2026 | Content extracted |
| D0486 | P04; Out-of-band management design/reference source (config) | version 10.3(6) Bios:version 05.46 ; Reviewed detail: VD007 | Filename: 2026-09-01; Running configuration last done at: Thu Aug 27 15:53:35 2026; Time: Tue Sep  1 04:38:58 2026 | Content extracted |
| D0487 | P04; Out-of-band management design/reference source (config) | version 10.3(6) Bios:version 05.46 ; Reviewed detail: VD007 | Filename: 2026-09-01; Running configuration last done at: Thu Aug 27 15:42:11 2026; Time: Tue Sep  1 04:40:14 2026 | Content extracted |
| D0488 | P04; Out-of-band management design/reference source (txt) | FG201F-7.4.11-FW-build2878-260126; Reviewed detail: VD005 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0489 | P04; Out-of-band management design/reference source (txt) | version 10.3(6) Bios:version 01.09 ; Reviewed detail: VD008 | Running configuration last done at: Thu Sep  3 07:28:52 2026; Time: Thu Sep  3 10:01:21 2026 | Content extracted |
| D0490 | P04; Out-of-band management design/reference source (txt) | FG201F-7.4.11-FW-build2878-260126; Reviewed detail: VD005 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0491 | P04; Out-of-band management design/reference source (txt) | version 10.3(6) Bios:version 01.09 ; Reviewed detail: VD008 | Running configuration last done at: Mon Aug 31 07:47:59 2026; Time: Thu Sep  3 10:03:39 2026 | Content extracted |
| D0492 | P04; Out-of-band management design/reference source (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0493 | P04; Out-of-band management design/reference source (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0494 | P04; Out-of-band management design/reference source (txt) | version 10.3(6) Bios:version 01.09 ; Reviewed detail: VD008 | Running configuration last done at: Mon Aug 31 07:48:31 2026; Time: Thu Sep  3 10:04:24 2026 | Content extracted |
| D0495 | P04; Out-of-band management design/reference source (txt) | version 10.3(6) Bios:version 01.09 ; Reviewed detail: VD008 | Running configuration last done at: Thu Sep  3 07:29:21 2026; Time: Thu Sep  3 10:02:54 2026 | Content extracted |
| D0496 | P04; Out-of-band management design/reference source (txt) | version 10.3(6) Bios:version 01.09 ; Reviewed detail: VD009 | Running configuration last done at: Tue Feb 10 09:10:21 2026; Time: Thu Sep  3 08:30:34 2026 | Content extracted |
| D0497 | P04; Out-of-band management design/reference source (txt) | version 10.3(6) Bios:version 01.09 ; Reviewed detail: VD009 | Running configuration last done at: Tue Feb 10 09:08:27 2026; Time: Thu Sep  3 08:30:20 2026 | Content extracted |
| D0498 | P04; Out-of-band management design/reference source (config) | version 17.9; Reviewed detail: VD006 | Filename: 2026-09-01; Last configuration change at 08:47:02 PST Tue Feb 24 2026; NVRAM config last updated at 11:09:59 PDT Fri Aug 15 2025 | Content extracted |
| D0499 | P04; Out-of-band management design/reference source (config) | version 17.9; Reviewed detail: VD006 | Filename: 2026-09-01; Last configuration change at 08:47:02 PST Tue Feb 24 2026; NVRAM config last updated at 11:09:00 PDT Fri Aug 15 2025 | Content extracted |
| D0500 | P04; Out-of-band management design/reference source (config) | version 17.9; Reviewed detail: VD006 | Filename: 2026-09-01; Last configuration change at 04:18:32 PDT Tue Aug 11 2026; NVRAM config last updated at 11:45:24 PDT Fri Aug 15 2025 | Content extracted |
| D0501 | P04; Out-of-band management design/reference source (config) | version 10.3(6) Bios:version 01.09 ; Reviewed detail: VD009 | Filename: 2026-09-01; Running configuration last done at: Tue Feb 10 09:13:52 2026; Time: Tue Sep  1 04:30:34 2026 | Content extracted |
| D0502 | P04; Out-of-band management design/reference source (config) | version 10.3(6) Bios:version 01.09 ; Reviewed detail: VD009 | Filename: 2026-09-01; Running configuration last done at: Mon Apr 27 09:02:23 2026; Time: Tue Sep  1 04:35:27 2026 | Content extracted |
| D0503 | P04; Out-of-band management design/reference source (config) | version 17.9; Reviewed detail: VD006 | Filename: 2026-09-01; Last configuration change at 04:18:05 PDT Tue Aug 11 2026; NVRAM config last updated at 11:44:06 PDT Fri Aug 15 2025 | Content extracted |
| D0504 | P04; Out-of-band management design/reference source (config) | version 10.3(6) Bios:version 01.09 ; Reviewed detail: VD009 | Filename: 2026-09-01; Running configuration last done at: Wed Jun 17 05:57:35 2026; Time: Tue Sep  1 04:38:18 2026 | Content extracted |
| D0505 | P04; Out-of-band management design/reference source (config) | version 10.3(6) Bios:version 01.09 ; Reviewed detail: VD009 | Filename: 2026-09-01; Running configuration last done at: Mon Apr 27 09:03:30 2026; Time: Tue Sep  1 04:35:27 2026 | Content extracted |
| D0506 | P04; Out-of-band management design/reference source (config) | version 10.3(6) Bios:version 01.09 ; Reviewed detail: VD009 | Filename: 2026-09-01; Running configuration last done at: Tue Feb 10 09:14:53 2026; Time: Tue Sep  1 04:31:56 2026 | Content extracted |
| D0507 | P04; Out-of-band management design/reference source (config) | version 10.3(6) Bios:version 01.09 ; Reviewed detail: VD009 | Filename: 2026-09-01; Running configuration last done at: Wed Jun 17 05:55:46 2026; Time: Tue Sep  1 04:38:18 2026 | Content extracted |
| D0508 | P04; Out-of-band management design/reference source (docx) | Reviewed detail: VD025 | document_created: 2026-09-01T21:47:00Z; document_modified: 2026-09-03T00:09:00Z | Content extracted |
| D0509 | Unassigned source context; Technical source; no project inferred from filename alone (txt) | version 10.3(6) Bios:version 01.09 ; Reviewed detail: VD009 | Running configuration last done at: Tue Feb 10 09:13:52 2026; Time: Tue Sep  1 16:21:19 2026; Time: Tue Sep  1 16:21:23 2026; Time: Tue Sep  1 16:21:28 2026; Time: Tue Sep  1 16:21:31 2026 | Content extracted |
| D0510 | P12; F5 platform diagnostic evidence (txt) | Reviewed detail: VD020 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0511 | P12; F5 platform diagnostic evidence (txt) | Reviewed detail: VD020 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0512 | P04; Out-of-band management design/reference source (vsdx) | Not established by structured fields | document_created: 2024-06-18T17:09:51Z; document_modified: 2024-12-05T18:12:46Z | Content extracted |
| D0513 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0514 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0515 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0516 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0517 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0518 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0; Reviewed detail: VD019 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0519 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0; Reviewed detail: VD019 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0520 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0; Reviewed detail: VD019 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0521 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0; Reviewed detail: VD019 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0522 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0523 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0524 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0525 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0526 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML version=11.1.0; XML detail-version=11.1.13; XML cfg-version=11.1.0; Reviewed detail: VD019 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0527 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML version=11.2.0; XML detail-version=11.2.10; XML cfg-version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0528 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML version=11.2.0; XML detail-version=11.2.10; XML cfg-version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0529 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.1.0; XML detail-version=11.1.13; XML version=11.1.0; Reviewed detail: VD019 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0530 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML version=11.2.0; XML detail-version=11.2.10; XML cfg-version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0531 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0; Reviewed detail: VD019 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0532 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML version=11.2.0; XML detail-version=11.2.10; XML cfg-version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0533 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0534 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0535 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0536 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0537 | Unassigned source context; Technical source; no project inferred from filename alone (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0538 | P12; F5 platform diagnostic evidence (png) | Reviewed detail: VD027 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0539 | Unassigned source context; Technical source; no project inferred from filename alone (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0540 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.1.0; XML detail-version=11.1.13; XML version=11.1.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0541 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0542 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0543 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0544 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0545 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0546 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML version=11.1.0; XML detail-version=11.1.13; XML cfg-version=11.1.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0547 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0548 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML version=11.2.0; XML detail-version=11.2.10; XML cfg-version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0549 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0550 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML version=11.2.0; XML detail-version=11.2.10; XML cfg-version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0551 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML version=11.2.0; XML detail-version=11.2.10; XML cfg-version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0552 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML version=11.2.0; XML detail-version=11.2.10; XML cfg-version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0553 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.1.0; XML detail-version=11.1.16; XML version=11.1.0; Reviewed detail: VD019 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0554 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0555 | P01 / P02; Firewall hardware migration/import evidence (tgz) | XML cfg-version=11.2.0; XML detail-version=11.2.10; XML version=11.2.0 | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0556 | P05 / P06; Prisma browser/access migration source (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0557 | P05 / P06; Prisma browser/access migration source (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0558 | Unassigned source context; Technical source; no project inferred from filename alone (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0559 | P05 / P06; Prisma browser/access migration source (json) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0560 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0561 | P13; Enterprise routing configuration reference (txt) | version 16.9; Reviewed detail: VD010 | Last configuration change at 15:50:18 UTC Mon Jun 8 2026 | Content extracted |
| D0562 | Unassigned source context; Technical source; no project inferred from filename alone (txt) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0563 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |
| D0564 | P13; Enterprise routing configuration reference (txt) | version 17.6; Reviewed detail: VD011 | Last configuration change at 14:51:49 UTC Mon Jun 15 2026; NVRAM config last updated at 14:31:31 UTC Wed Jun 3 2026 | Content extracted |
| D0565 | P13; Enterprise routing configuration reference (txt) | version 16.12; Reviewed detail: VD012 | Last configuration change at 07:28:07 PDT Wed Jun 3 2026; NVRAM config last updated at 07:28:08 PDT Wed Jun 3 2026 | Content extracted |
| D0566 | Unassigned source context; Technical source; no project inferred from filename alone (png) | Not established by structured fields | No explicit filename/property/configuration-clock date extracted | Content extracted |

## Boundaries and remaining precision gaps

- Model numbers from a neighbor table or authored KB establish documented platform exposure; they do not prove a new installation of every model or a physical device count.
- The archived PAN detail-version values describe particular configuration/template members. Generic vendor content minver attributes, IP addresses that resemble versions, document-generator software, and unrelated personal applications were excluded.
- Hardware serials, private names, addresses, credentials and quote prices are not included. Public hardware model numbers and software release strings are retained.
- The PAN release-comparison filename/body conflict remains unresolved. The separate DLP 5.0.4 CLI evidence identifies that installed plugin without rewriting an ambiguous meeting statement.
- The Nexus 10.3.6-to-10.5.6 ISSU initiative remains planning/qualification as of October 21. No upgrade completion is inferred from the new version inventory.
- Exact software releases remain unknown for products without explicit evidence; platform familiarity is preserved without inventing builds.
