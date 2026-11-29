# P16 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Performed migration and hardening; acceptance limits. Personal policy migration and hardening are confirmed. Later snapshots show replacement ports connected and successful specific routing repairs. Exact full-fleet acceptance, downtime and every unresolved worksheet requirement are not established.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P16 Barracuda-to-FortiGate firewall platform migration

**Latest personally confirmed implementation:** Assessed existing Barracuda rules to determine which remained necessary, tightened overly broad access (many legacy rules were any/any), and redeployed the required policy to FortiGate using FortiManager metavariables. This is performed security-policy engineering and implementation. Later evidence includes user-authored staged regional plans, a six-sheet rule workbook, central-services decomposition, Cisco LACP staging and later connected-port snapshots. The February session below is an earlier snapshot, not a limit on the current contribution. Detailed later evidence follows under “P16 expanded implementation evidence.”

**Earlier February-session personal work:** Participated in a full technical working session reviewing reusable FortiManager provisioning for the migration. Arranged recording; saved the intended template order; contributed aggregate-interface naming; asked about FortiOS CLI structure, ADOM/VDOM scope and template-group/policy-package separation; caught a metadata-variable typo that the colleague corrected; reviewed site-specific values; coordinated hostname conventions with another engineer; and owned release/change and hosting-provider shipping/receiving documentation requiring exact device identity mapping. Also discussed staging/change-window dependencies, described a planned separate lab, and requested inclusion in later VIP/Cloudflare and policy design reviews.

**Problem and architecture:** Replace a legacy Barracuda firewall environment with FortiGate 80F HA pairs while retaining existing Cisco core switches for primary routing. Adapt a reference configuration from another FortiGate model, remove conflicting factory/default references, create reusable site-variable configuration, and coordinate physical/provider readiness. The design includes a core-facing aggregate, dependent VLANs, loopback and zones, two WAN underlays, and four IPsec overlays toward two data-center/headend destinations.

**FortiManager work:** Six ordered CLI templates cover interfaces/zones, routing, VPN, SD-WAN, system, and authentication. Metadata variables represent per-site/device values. The supplied templates and provisioning group are attributed to the author under the October 21 clarification; a grouping-order issue was corrected by adding the templates in sequence. The user reviewed the order and caught a misspelled variable. Device provisioning remained separate from the policy package, and full clean-device validation was deferred until hardware was available. The visible test device runs FortiOS 7.0.14; tentative discussion of other releases is not a completed upgrade.

**Routing and VPN detail:** Community lists feed route maps and BGP policy; incoming route attributes are mapped to tags used by SD-WAN. The target includes four tunnel-related BGP neighbor relationships and loopback/site-prefix advertisement. The colleague demonstrated an advertised-route dependency on an existing corresponding route. Unneeded copied ACL/route-map/redistribution test configuration was reviewed for removal. The user questioned ACL matching and redistribution purpose. Four IPsec tunnels represent two WAN paths to each of two headends, with phase-one/phase-two and local-identity configuration under review.

**SD-WAN and system detail:** Six members comprise two WAN interfaces and four tunnels. Three custom zones and three custom health checks cover Internet and two data-center destinations. The discussion includes latency, jitter, loss, member/neighbor reference consistency after renumbering, route-tag steering, private-to-private fallback and special local-out handling. Static default routing must preserve staging management reachability. System scope includes central management, NTP, SNMP/logging, banner and unused SSL VPN settings. FortiAnalyzer integration remained dependent on management/ADOM scope; RADIUS/FortiAuthenticator was not operational on the test device. Do not claim those services were fully deployed.

**Legacy operations evidence:** A separate approximately 58-minute Barracuda recording visually shows route editing, Box Network Activation, ping checks, service/HA state and filtered firewall history. A displayed TCP 3128 flow was allowed while a different source's flow hit a catchall block; this is not a proven final incident resolution. The video has no supplied transcript, and visible remote operations belong to a colleague's shared screen. A separate runbook describes preferred-primary restoration: stop if partner state is UNKNOWN; block the secondary server; verify partner PRIMARY; then stop the secondary server and verify local STANDBY. Authorship, execution count and measured recovery time are not established.

**Inventory and scale:** The legacy workbook has 85 data rows, 79 non-placeholder address entries, 74 unique address strings, six unavailable mappings, seven CIDR-formatted values and four repeated-address groups. It mixes physical/site/HA/management/network/alias records. These figures must not be rewritten as 85 migrated firewalls, 74 sites, or 170 appliances. Six templates, four tunnels and the SD-WAN counts describe reviewed design scope, not completed rollout totals.

**Outcome, reconciled with later evidence:** The February session established peer-review/coordination contributions and a corrected variable typo; later direct confirmation establishes personal policy assessment, tightening and FortiManager metavariable-based redeployment. Later port snapshots show the replacement-firewall physical ports connected. Exact fleet completion, independently measured downtime/failover, complete lab execution, final per-flow NAT mappings, logging/AAA acceptance and resolution of every pending worksheet requirement remain unquantified. The October 21 clarification confirms ownership of the supplied CLI templates.

---

### P16 expanded implementation evidence

This extension supersedes the earlier session-only scope wherever later direct confirmation or a later snapshot establishes more.

### 15. Personally implemented policy migration and security improvement

**Problem:** Existing Barracuda policy contained overly broad access, including many any/any rules. A platform replacement needed to preserve required application and administrative connectivity while removing unnecessary access and translating policy into centrally managed Fortinet configuration.

**Personal work, directly confirmed:** Assessed the existing rules for continuing need; identified rules that were still necessary; tightened security on retained rules; redeployed the resulting policy on FortiGate through FortiManager using metavariables. The supplied, user-authored workbooks preserve source/destination/service analysis, object groupings, proposed rule families, dependency questions, site differences and target mappings.

**Outcome:** Required policies were redeployed with tighter scope, as explicitly confirmed by the user. The batch does not provide a reliable total migrated-rule count, percentage reduction in any/any rules, independently measured risk reduction, or complete per-site acceptance register. Keep the performed accomplishment; omit invented totals.

**Technical distinction:** FortiManager metavariables encode site-specific values for reusable configuration and policy references. This is confirmed configuration parameterization experience. It does not, by itself, demonstrate a user-written Python program, Ansible playbook, Terraform module, API integration beyond the supplied provisioning-template work now attributed to the author.

### 16. Rule engineering details preserved in the workbooks

The rule workbook has five regional worksheets and one central/hub worksheet. It mixes source policy, reference policy copied between tabs, target rules, multirow source/destination lists, implementation legends and pending requirements. Populated rows are not a migrated-rule count.

| Engineering task | Specific evidence and significance |
|---|---|
| Establish source-policy intent | Recorded legacy rule names, services, source objects, destination objects, source-NAT behavior, needed changes, functional contacts and change specifics. Some site rules were explicitly marked unnecessary after discussion with an owner. |
| Replace broad Internet access | Identified rules using unrestricted services or broad Internet destinations, including negated-private-address destination scope. Recorded the need to restrict source, destination and service, or divide a broad rule into smaller purpose-specific policies. |
| Consolidate software-update access | Grouped appropriate Linux/application/database/proxy sources toward approved repository destinations, with HTTPS-only proposals where the worksheet explicitly says to remove HTTP. |
| Restrict vendor service dependencies | Defined QNAP vendor endpoint groups, Red Hat/Ansible and Quay endpoint groups, and a FortiGate predefined Rapid7 destination group. Those are network allowlisting dependencies; they do not establish administration of those products. |
| Remove duplicate or unnecessary rules | Marked an administrative Internet rule as duplicate and a broad LAN rule as a deletion candidate subject to owner confirmation. Other site-specific task/service and obsolete remote-access entries were marked unnecessary. These row annotations are not proof every deletion was executed. |
| Preserve justified traffic | Left a narrowly defined security telemetry/phone-home rule unchanged in the worksheet where no change was needed. Policy review was selective rather than indiscriminate removal. |
| Translate objects and semantics | Distinguished legacy application servers, database nodes, administrator systems, new platform networks and central mapped networks. One worksheet notes that manager object terminology for nodes/VIPs and data/subnets differs from the source terminology. |
| Map policy at the hub | The hub sheet records five FortiManager variable roles for cluster VIP, management network, management service/VIP network, workload network and workload service/VIP network. It maps requirement families to manager-side rules for HTTPS, SSH, SMB, platform APIs, database administration and public ingress. Actual variable names are omitted. |
| Reconcile NAT | Distinguished dynamic outbound NAT, original-source private traffic, and public ingress destination translation. The legacy platform used source and destination NAT for an ingress path; the worksheet explicitly asks how that should translate to FortiGate. Do not invent the final NAT mode for every flow. |
| Track incomplete requirements | Nine additional dependency families are explicitly introduced as still requiring implementation and DevOps review in the source snapshot. They include logging, cloud file access, reporting, partner integrations, analytics, object storage, support tools, NAS transfer and alerting. Later direct policy work does not prove that every row in this older pending list was completed. |

One worksheet includes legends for implementation on the legacy platform and in FortiManager. These are useful workflow context, but color alone is not a dated acceptance record. The workbook retains broad provider-address groups and some inherited service lists alongside the tightened proposals; do not claim every documented candidate already satisfies least privilege.

A separate central-services decomposition workbook breaks a broad site-to-central rule into **12 source/destination assessment combinations**, and the reverse direction into **9 combinations**. It proposes **4 replacement rule families in each direction**, or **8 total**. These are 21 assessment combinations and eight design families, not 21 installed rules. The return-direction worksheet contains dynamic RPC scope notes requiring further interpretation; final service ranges are not assumed.

Preserved central-service requirements include DNS, NTP, SNMP, syslog, FortiAnalyzer, Splunk, SSH/HTTPS administration, remote management, directory services, file access, platform API access and database administration. Internal service-to-host mappings are omitted.

### 17. Staged migration planning and operational sequence

Three detailed user-authored plans, two further regional plans and a first-day checklist document a staged approach across five regional environments. The same steps recur with site-specific differences; they must not be counted as five independently verified completed cutovers.

1. **Physical and WAN preparation:** Rack/power and HA wiring, stage WAN/LAN switch ports, prepare core-facing connectivity, confirm management and tunnel reachability, maintain rack/port documentation, reserve loopback information and prepare change/release records.
2. **Move management paths first:** Retrieve configuration in FortiManager; update site metavariables while initially withholding application/public-address changes; verify the core-facing aggregate address, BGP and, in explicit variants, HA synchronization. Keep the provisioning template attached until relevant metavariables have been applied, then remove/retrieve at the documented point.
3. **Coordinate both ends of routing:** Add core routes through the target firewall; redirect central legacy-firewall routes through the headend FortiGate; activate network configuration on both legacy members where specified. Disable the old TINA tunnel paths and remove or replace their remote-network definitions in the planned order. Preserve access to the legacy firewall management addresses through the core during transition.
4. **Validate operational services:** Check management from central and remote access paths; confirm internal DNS, NTP and FortiAnalyzer settings; retrieve manager configuration; have DevOps validate application reachability. Several plans separate a management stabilization interval from the later production cutover.
5. **Drain an application origin:** Notify relevant teams/partners, establish a baseline, coordinate Cloudflare origin draining, and wait for legacy active sessions to clear before moving that leg.
6. **Move address/NAT/routing ownership:** Change FortiManager VIP/metavariable values and installation targets, inspect the resulting FortiGate VIPs, shut the old ISP-facing path, move the relevant public address/secondary addresses, and replace the core default route as required for that leg. Preserve expected outbound source identity where partner allowlists depend on it.
7. **Restore traffic progressively:** Plans describe staged Cloudflare traffic weighting, DevOps tests, outbound/NAT validation and deny-log review. Repeat for the other leg and restore the intended balance. Weight values and outage estimates in the plans are procedural targets, not measured availability outcomes.
8. **Remove stale routing and complete operations:** Review old OSPF and route-map/policy-based-routing attachments, update monitoring, retrieve/save configuration, and later remove legacy hardware and stale port assignments. A site-specific carrier route is an additional dependency; the workbook shows that multiple public address blocks do not always mean separate physical circuits.

This sequence shows attention to dependency order, coexistence, management reachability, session continuity, application-owner validation, public NAT identity and operational handover. It is not a universal deployment runbook or proof that each listed step was completed at every location.

### 18. Cisco staging, physical integration and later snapshots

The supplied Cisco CLI transcript defines **two LACP port-channels**, each with two physical members spread across the two switch-stack members. It uses explicit LACP protocol selection and active negotiation, restricted trunk VLAN lists, two WAN-facing access ports and four LAN trunk members. The transcript shows staged physical ports disabled and a successful configuration save. This is concrete configured-and-saved staging evidence.

A separate earlier port-map workbook and a later network-reference workbook each contain **119 interface records**, including logical interfaces. Comparing them finds **17 changed records**: nine disabled-to-connected, four connected-to-not-connected, two not-connected-to-connected and two disabled-to-not-connected. The eight physical ports labeled for the replacement firewalls are disabled in the earlier snapshot and connected in the later one. This corroborates progression beyond initial staging. It does not independently prove end-to-end application acceptance, all HA failover tests, or a fleet-wide completion count.

The configured WAN access VLAN in one CLI excerpt differs from a plan's corresponding description. This remains a source reconciliation point; there is no evidence here of the user discovering or correcting that discrepancy during the change. Keep it out of an accomplishment claim.

The network-reference workbook contains **20 sheets, 16 populated**: a consolidated network table, five rack-elevation sheets, four populated port maps, three populated VLAN tables and three populated core-interface/configuration sheets. Four placeholder sheets are empty. One rack sheet retains another site's labels. Treat it as working documentation with known copy-forward remnants, not a perfectly reconciled asset database. Rack-unit positions, addresses, circuits, serials and customer/site details are omitted.

### 19. Cloudflare, DevOps and application traffic validation

The full supplied Cloudflare walkthrough transcript lasts approximately **21 minutes 39 seconds**. Sixteen sampled recording frames corroborate DNS/load-balancing navigation, origin settings and Wavefront dashboards. The review did not independently transcribe the audio continuously.

| Approximate time | Personally attributable contribution |
|---|---|
| 2:26–3:00 | Asked how DNS entries correspond to actual load-balancer/origin objects; explained the expected coexistence of legacy and new-platform public endpoints; referenced prior migration traffic weighting. |
| 4:23–6:00 | Asked about Cloudflare's role beyond DNS, guided the discussion to traffic management, requested inspection of a pool without changes, and identified a displayed new-platform-only 50/50 origin arrangement. |
| 7:52 onward | Distinguished Cloudflare traffic steering from Wavefront's application/partner monitoring role; investigated why the network team could not see the same dashboards. |
| Around 16:20 | Connected previous migration troubleshooting to visible drops in application graphs. A brief gap or a longer flat interval is not, without correlation, proof of a particular outage or root cause. |
| 19:38 | Requested an access request for the network engineering group and a colleague, identifying the service-management workflow. The recording does not show access being granted. |
| 20:17–20:52 | Identified the lack of forwarding from these environments to the central log aggregator and proposed live DevOps traffic generation correlated immediately with locally available firewall logs to validate a partner rule. Execution/results of that proposed follow-up are not shown. |

The colleague controlled the shared-screen demonstration. Do not claim the user personally created the displayed DNS records/pools or changed weights in this meeting. Migration plans and discussion support operational coordination around Cloudflare. Wavefront token/quota issues were discussed as possible explanations by others; no user-performed repair is established.

### 20. Traffic evidence and allowlist investigation

The supplied traffic corpus was fully parsed for this inventory. These are **new review calculations**, not a claim that the user manually reviewed that many records or wrote the parser.

| Source | Records | Distinct source address values | Distinct destination address values | Distinct session-ID values within that export |
|---|---:|---:|---:|---:|
| RG-13, broad HTTPS policy capture A | 33,362 | 11 | 140 | 30,387 |
| RG-14, broad HTTPS policy capture B | 37,734 | 12 | 179 | 34,302 |
| RG-15, broad HTTPS policy capture C | 31,711 | 11 | 129 | 28,885 |
| RG-18, platform ingress/proxy capture | 1,290 | 570 | 2 | 927 |

The three broad-policy exports contain **102,807 records**; all four contain **104,097 records**. The broad captures span portions of 25–26 August 2025, while the proxy capture spans approximately 19 minutes on 1 August 2025 using the device date/time fields. Unequal windows prevent a fair volume comparison between locations.

All supplied records are forward TCP traffic to destination port 443, with positive sent and received byte counters. Actions include accept, close, client reset and server reset. The files contain no deny action and no hostname field; every record's application category is unscanned. This corpus does not by itself prove application success, malicious traffic, decrypted inspection, a DNS-to-IP mapping, an outage root cause or the absence of denied traffic elsewhere. Session updates account for repeated session IDs; record count is not session count, user count or customer count. Byte counters are not summed into a throughput claim.

The partner-analysis workbook provides complementary domain and object context:

- Three site-specific broad-rule domain lists contain 10, 10 and 9 entries: **29 entries, 19 distinct domain strings, 4 common to all three lists**. Several entries in sections labeled unique are shared by two sites, so those labels must not be interpreted as mathematically exclusive sets.
- Five partner-object inventories contain **7, 13, 17, 8 and 16 entries**, totaling **61 entries**. They include both FQDN and address objects. These are object-list entries, not 61 unique organizations or completed integrations.
- Three dedicated Loggly-policy destination sets each contain **17 address values**. The corresponding broad-rule sets contain **5, 17 and 12 values**; each is a subset of its site's dedicated-rule list. This supports investigation of policy matching/order and source/scope differences, but does not establish why traffic used the broad rule. Do not claim missing destinations, DNS rotation or a repaired shadowing issue based on these sets alone.
- A color legend marks some candidates as not to be unblocked. The workbook is evidence of selective review; it is not a blanket instruction to allow every observed destination.

### 21. Process improvements and professional responsibilities

Documented lessons include applying metavariables before detaching templates; delaying legacy management-address changes until dependencies are ready; checking BGP and interface values before routing changes; adding NTP/DNS/logging requirements to reusable configuration; saving core configurations; and aligning device names between platforms. One plan explicitly separates the **change driver** from the **communicator**, improving attention to technical execution while keeping application stakeholders informed. No numerical time saving or error reduction is supplied.

The sources connect network engineering with DevOps, application owners, systems engineering, security tooling owners, central-network teams, remote/provider staff and change/release processes. They include partner notifications, application tests, external egress identity, monitoring updates, documentation and access-request coordination. This is technical ownership and cross-team delivery, without an inferred people-management title, direct-report count or budget authority.

Troubleshooting notes include missing return traffic to a partner, potential external allowlisting, host-firewall dependencies, temporary management loss during route transition, stale PBR/OSPF paths, and limits of centralized log visibility. These are source-specific observations and hypotheses; only explicitly confirmed fixes should become resolved-incident claims.

### 22. Current-batch source register and review coverage

| ID | Sanitized source description | Coverage |
|---|---|---|
| U-RG | Current user clarification | Personal rule assessment/tightening/redeployment; TKG network design; StorMagic/application architecture and deployment. |
| RG-01, RG-02, RG-05 | Three detailed regional migration plans | Full paragraph/table text; document properties credit the user. No embedded images. |
| RG-03, RG-04, RG-08 | First-day checklist and two further regional migration notes | Complete local text. |
| RG-06 | Central-services rule-decomposition workbook | All populated cells, styles and comments; second sheet empty. |
| RG-07 | Six-sheet legacy/target policy workbook | All populated cells, comments, styles, legends and unique requirement variants reviewed. User credited in properties. |
| RG-09 | Earlier switch port-map workbook | All interface records; compared with later workbook. |
| RG-10 | Cisco firewall-staging CLI | Complete text, interface state and save output. |
| RG-11 | Twenty-sheet network reference | All populated cells and hidden-row content extracted; rack, port, VLAN and SVI evidence reconciled; four empty sheets retained as coverage limits. |
| RG-12 | Partner and Loggly analysis workbook | All three sheets, lists and set relationships reviewed. |
| RG-13–RG-15 | Three broad HTTPS-rule traffic exports | Every nonempty record parsed; identifier values kept out of deliverables. |
| RG-16–RG-17 | Cloudflare recording and supplied transcript | Full transcript; 16 sampled frames across the 21:38.7 recording. Transcript participant images are not topology evidence. |
| RG-18 | Platform proxy memory/forward traffic export | All 1,290 records parsed. |
| RG-19 | Working Visio diagram | All seven pages extracted and rendered. First page contains partial network elements mixed with apparent training-template remnants; remaining six are title/credit placeholders. Not seven completed architecture diagrams. |
| RG-20 | StorMagic/application switch configuration | Complete CLI intent and verification-command list; detailed in the storage-network companion. |

Original attachment filenames, company identifiers and local private source paths are deliberately omitted. Source IDs are traceability labels for this inventory, not public document links.




---

### P16 follow-up implementation, troubleshooting and cutover design

### 24. Follow-up evidence: personal contribution and chronology

Updated 25 September 2026 from the follow-up attachment batch. This section supplements sections 1–23 and preserves the sequence of discoveries in the working sessions. The user's direct confirmation of personally reviewing, hardening and redeploying policy remains the controlling evidence of implementation. Earlier meetings establish preparation and individual contributions; they do not reduce the completed work to a proposal.

**Engineering problem:** Replace a legacy firewall platform while retaining application, central-services and remote-management connectivity; convert broad legacy access into justified policy; accommodate regional physical/WAN differences; and make the new platform reusable through FortiManager metavariables. The legacy devices were not operating as a conventional synchronized HA pair. Their physical connections and some policy/NAT behavior differed, making examination of both appliances necessary.

**Personally performed or explicitly reported:** Legacy rule necessity assessment and security tightening; FortiManager metavariable-based policy redeployment; Cisco firewall-port staging and verification at two initial locations; review of live core-interface data; restrictive trunk design decisions; preparation of release notes reported completed and approved for five sites; rack-elevation/documentation work; collaborative cutover/runbook development; direct legacy-firewall interface, rule and traffic inspection; correction of a proposed rule-retirement decision after inspecting the second appliance; and technical coordination with engineering, application and project stakeholders.

**Collaborative work:** A colleague prepared the reusable six-template provisioning set and drove many FortiManager screen operations. Other engineers executed the BGP prefix-policy repair shown in the later meeting. The user supplied design questions, source information, a subnet-summary calculation, review, testing requirements and policy ownership. These contributions are valuable without transferring colleagues' implementation authorship.

| Session | Personal actions and observed result |
|---|---|
| December 2024 knowledge transfer, RF-03/RF-04 | Set up/tested remote-access workflows using Devolutions Remote Desktop Manager and Barracuda Network Access Client; tested VPN and core SSH access across five regional environments; inspected Cisco switching state. RDP access remained problematic in this session. |
| February 2025 staging, RF-15 | Helped guide model-device/HA preparation, discussed template/policy installation and configuration state, asked for exact VIP installation errors, caught a second-heartbeat-interface error and took responsibility for initial rack-elevation documentation. Successful staging/install states were reported by the colleague. |
| March 2025 preparation, RF-10 | Collected/shared live switch port information; designed and discussed the six-port/two-port-channel staging pattern; advocated explicit trunk VLAN restrictions; began switch configuration; reported five-site release notes complete and approved. |
| March 2025 preparation continuation, RF-09 | Reported completing the second initial site's port staging, inspected the resulting configuration and saved it; co-developed the staged migration sequence and management-access policy approach. |
| March 2025 routing/cutover working session, RF-08/RF-07 | Participated in route/policy verification, used a subnet-summary calculator, defined independent origin/HA tests, inspected both legacy firewalls and revised the integration-port design after finding active traffic on the second appliance. |

Session dates describe the evidence, not employment dates, the full project duration or proof of final production acceptance.

### 25. Legacy rule inventory and cross-platform policy engineering

Two source exports contain **70 and 72 rule entries**, respectively. Both workbook properties credit the user. The counts below are newly calculated from populated rule rows; headers, section labels and blank rows are excluded. They describe the supplied snapshots, not unique estate-wide rules, completed migrations or the number of rules personally hardened.

| Source-policy section | Export A, RF-01 | Export B, RF-18 |
|---|---:|---:|
| TKG-related | 2 | 8 |
| Application-specific | 18 | 19 |
| External oversight/integration | 4 | 0 |
| Core infrastructure | 10 | 12 |
| Security dependencies | 22 | 20 |
| Dynamic section, including terminal deny | 14 | 13 |
| Total entries | 70 | 72 |

The action inventory is 26 original-source permits, 42 dynamic-NAT permits, one destination-NAT entry and one block in export A; export B has 23 original-source permits, 47 dynamic-NAT permits, one destination-NAT entry and one block. **142 combined source entries include two terminal denies.** Shared policies recur across locations. Do not convert this to 142 unique migrated rules or 140 tightened permits.

Seven and nine entries respectively contain an Any service description, including each terminal deny. An Any service value is not equivalent to any source/any destination/any service. The user's statement that many legacy rules were any/any remains a direct description of the broader work; these narrower export counts measure a different property.

Technical policy-review detail preserved by the exports:

- Reconciled source preservation, dynamic source NAT and destination NAT as separate behaviors. Legacy public ingress retained the original source in one flow; other TKG requirements described source-plus-destination translation. These are flow-specific requirements, not a contradiction to resolve by assuming one universal NAT policy.
- Considered application ingress/proxy services, administrator/utility hosts, container components, database hosts, central infrastructure, network devices, storage appliances and remote-access sources as distinct policy roles.
- Distinguished internal DNS, external DNS, NTP, SMTP, patch/update services and monitoring from application flows. Reviewed cloud/object-storage backup and reporting dependencies alongside vendor repositories, logging and alerting.
- Security-tool dependencies include CrowdStrike, Rapid7, Splunk/Cribl, Lansweeper, Duo, SecureLink, LDAP and Ansible-related access. Their presence demonstrates network-policy integration/review, not personal administration of every listed platform.
- Broad Internet fallback rules coexist with more specific logging, monitoring and partner rules. This helps explain why subsequent broad-policy traffic analysis mattered; it does not itself establish shadowing, a matching defect or its resolution.
- Site differences include external-integration rules and differing NAT choices for similar central-service functions. Reusing one site's policy without checking the other would lose meaningful requirements.
- The smaller dynamic-rule workbook, RF-02, preserves 11 legacy dynamic rules and a proposed consolidated Linux HTTPS/repository rule. This overlaps earlier rule-workbook evidence and is not an additional independent migration achievement.
- During the preparation session the user described temporary dynamic access still needed on the legacy platform while application requirements were incomplete. Preserve this alongside hardening of the target platform. Do not claim that every broad exception was eliminated at all times or across both platforms simultaneously.

The strongest completed security-engineering claim remains personal review of rule necessity, tightening of retained access and FortiManager-based deployment on the replacement platform. Exact reduction percentage, final rule count and every individual rule's acceptance result are not recorded.

### 26. FortiManager variables, HA staging and installation troubleshooting

RF-16 is a **49-entry filled variable reference**: 38 legacy/site-prefixed entries and 11 TKG-prefixed entries. It is a reference mapping, not 49 scripts or proof of 49 automated deployments. Values are excluded here. Role families cover administration, automation, security scanning, legacy databases and containers, core/transit, site summaries, loopback/hostname, directory services, storage, SMTP, patching, monitoring, virtualization management, WAN aliases, legacy ingress and new-platform network/ingress roles.

Public ingress addresses and internal mapped targets are represented separately for both legacy and new-platform proxies. This distinction mattered during troubleshooting; an external VIP value, an internal server target and the firewall's own interface address must not be treated as interchangeable fields. The public portfolio contains newly invented variable names and blank values rather than this original reference.

The February staging discussion records the following collaborative workflow and troubleshooting:

1. Prepared a FortiManager model-device/HA definition, reviewed member identity, priorities, heartbeat links and firmware-enforcement settings. The user helped guide the setup. Physical cabling and firmware operations described by the colleague remain the colleague's work.
2. Onboarded/synchronized an HA pair while retaining the expected variable values. The colleague reported successful device state during the session.
3. Used a pre-provisioning operation to remove a default policy and release physical interfaces from a factory virtual switch. Subsequent CLI-template installation reached a synchronized state. The earlier six-template authorship remains with the colleague.
4. The user asked about Install Wizard versus quick installation and reviewed preview/synchronization implications. This demonstrates manager workflow investigation without turning an informal discussion into universal vendor behavior.
5. Investigated a policy-install failure involving VIP external-interface change/reference handling. The user requested the full error and clarified which external VIPs were affected. The colleague reviewed variable values, separated public/internal mappings and removed a redundant mapping. Validation subsequently passed and installation began. The record supports a repaired staging/install issue; it does not isolate one formally proven vendor defect or imply the user authored every corrective edit.
6. The user specifically caught an incorrect second HA heartbeat-interface reference, which the colleague corrected. This is a separate peer-review contribution from the variable typo identified in the earlier batch.
7. A WAN-alias template push failed when an alias containing spaces was not quoted. The supplied work records a quoting correction and successful installation with the expected aliases. The October 21 clarification attributes this supplied project work to the author.
8. Deletion of a local default administrator was followed by an install preview proposing to recreate it. The colleague retrieved configuration; the next preview no longer proposed recreation. The user asked how retrieval related to template changes, clarifying the distinction between device configuration, manager database, templates and policy. No claim that retrieval universally resolves every reconciliation problem is warranted.
9. Reviewed staging-address isolation because a test device already had enterprise connectivity and could advertise routes. Dummy values in the staging environment were intentional; the original values are not publishable examples.

At the end of the session the device was described as configured/ready apart from placeholder values. Production cutover, every site's deployment, redundancy acceptance and zero downtime are separate outcomes. A colleague's rough build-time estimate is not a measured productivity result.

### 27. Personally configured Cisco staging and physical network preparation

The follow-up CLI capture, RF-06, supplies a second initial site's staging configuration. RF-09 approximately 0:17–3:57 explicitly records the user saying it was completed, checking the result and saving configuration. RF-08 approximately 2:51:30 also records the user's statement that the other initial site's port configuration had been done. Together with the earlier batch, this supports personal switch staging at **two initial sites**; do not count the repeated first-site evidence as a third deployment.

Each captured staging pattern contains:

- Two WAN access ports, one associated with each switch-stack member.
- Four LAN trunk member ports, divided between two LACP port-channels.
- One two-member port-channel per replacement firewall, with members distributed across the two-switch stack.
- LACP active mode and an explicitly restricted allowed-VLAN list on the new firewall trunks.
- Six physical interfaces intentionally left administratively shut down during preparation.
- Saved configuration, with the port-channels still not connected at this staging point.

The user chose unused ports, checked live interface state rather than trusting an old description, distinguished WAN access ports from LAN trunks and verified port-channel membership by firewall. The preparation discussion corrected an initial assumption that existing port-channels belonged to the legacy firewalls; some existing bundles actually served storage. This was an operational reason to inspect the current configuration rather than reuse assumptions.

The user advocated explicit allowed VLANs on the new firewall trunks and discussed the tradeoff between standardization/maintenance and exposure reduction. They compared VLAN inventory with trunk state and provided a Cisco configuration example to a colleague. The work was scoped to the new firewall connections; it was not a blanket reconfiguration of all existing trunks.

During verification the user observed the port-channel allowed-VLAN configuration reflected on member interfaces, and long VLAN lists represented across base/add statements in the displayed configuration. Record this as observed configuration behavior in the session; earlier tentative conversational explanations are not authoritative platform guidance.

Three additional interface snapshots, RF-11–RF-13, provide baseline evidence. They contain 116, 118 and 117 interface records, respectively, including 104 Gigabit physical-interface rows each, existing port-channels and one management-interface row. Each has the six candidate staging ports shown as not connected before the new descriptions/configuration. These are interface-table row counts, including unused/not-present interfaces and logical bundles, not 351 devices or 312 changed ports.

The baselines distinguish ESXi trunks, storage access/bundles, legacy firewall LAN/WAN, carrier access, monitoring, environmental/power-management and maintenance-port roles. Connected, not-connected and disabled states differ by site. Carrier labels were inconsistent: one label suggesting a second ISP appeared on the same access VLAN as the first. The team inspected actual VLAN/subnet context before making decisions. The reusable dual-WAN template must therefore remain separate from the carrier availability of any particular site.

The later eight-connected-firewall-port observation from the previous batch remains a later physical state. It does not contradict a six-port staging scope: later WAN additions and different capture times matter. No measured LACP failover or bandwidth result is supplied.

### 28. Phased cutover design, rollback preservation and acceptance planning

The March sessions show the user and a colleague developing a detailed sequence rather than treating hardware replacement as a single cable move. Phase numbering evolved during discussion; the engineering dependencies below are the stable concepts.

| Stage | Engineering details and personal contribution | Recorded boundary |
|---|---|---|
| Physical preparation and remote access | Stage core ports and HA devices, confirm the actual carrier handoff, preconfigure WAN values, disconnect a reused legacy WAN leg where required, cable/power the replacement and verify management-loopback access. The user clarified cabling, port/VLAN differences and policy prerequisites. | Working plan plus separately verified switch staging; shipping/racking completion is not established by this meeting. |
| Management/services transition | Connect replacement LAN trunks before moving central services. Apply site-specific variables while deferring public ingress variables. Add required specific routes at core and central boundaries; account for existing tunnel-created routes; retain management of legacy devices through their LAN management addresses. | The user questioned dependencies and requested a complete plan. Actual end-to-end management cutover is not shown in this session. |
| Application-origin transition | Apply the secondary-origin variable set, explicitly push from FortiManager and verify resolved device values, redirect Cloudflare toward the replacement path, test before disconnecting the remaining legacy device, then transition the other origin and default routing. | Collaboratively developed sequence; ordering and site-specific public-address details still required technical review. |
| Redundancy and application validation | Test origin selection separately from firewall HA role changes, cover both origins with each active firewall, and scope retesting to what changed. | User proposed the test strategy. Four origin/firewall combinations were discussed; execution and measured interruption are not shown. |
| Rollback and closeout | Keep legacy hardware available through validation; update remote-hands instructions rather than immediately returning equipment; retain known cable/management paths; document remaining issues. | User requested these controls; not evidence of an executed rollback or completed decommission. |

The user emphasized checking **all required policy-dependent functions**, including infrastructure and external dependencies, rather than validating only the flagship application. They suggested endpoint connectivity tests with the responsible systems/application engineers available. They also recognized that changing only one ingress target did not justify repeating every unrelated test. This is a concrete acceptance-planning and process-improvement contribution; the meeting does not show that all proposed tests were accepted or run.

The user explicitly asked when a FortiManager push occurred, when LAN connections were needed, when default routing should change, how to preserve legacy management, and whether a brief interruption could be avoided. Their concern about interruption is a design objective, not a zero-downtime achievement. The colleague's explanation of VIP ARP behavior was tentative; preserve the need to verify address ownership, not the explanation as proven product behavior.

Site-specific planning complexity included taking over a legacy secondary WAN address, differing carrier-facing VLANs, a site with two carrier contexts versus others with one, and two locations awaiting additional public-address capacity for the new platform. These were dependencies raised during planning; no claim that the user provisioned those circuits or obtained the address allocations is established.

### 29. Troubleshooting and architectural discoveries from the working sessions

### A. An apparently unused integration was active on the second legacy firewall

**Problem:** The team needed to decide whether unusual legacy integration rules and a physical interface had to survive migration. Looking at one appliance suggested the traffic lacked a viable route and that some rules had no usage. Stakeholder confirmation had not been obtained.

**Personal work:** The user operated the legacy management interface, inspected physical/interface configuration, filtered live/history traffic, checked policy directionality and usage, and questioned why a private destination was being sent toward the default/WAN path. They then inspected the second appliance instead of assuming both devices had equivalent connections.

**New evidence and correction:** The second appliance showed active traffic and a different attached integration. The first appliance's extra interface appeared associated with a console-management path; the second had the integration connection. At approximately 2:50:15 in RF-08, the user explicitly revised the assessment: the rules and a corresponding interface/network connection needed to be accounted for. They proposed connecting the integration through the core switch so it could be represented consistently to the new HA firewalls. The colleague agreed a new VLAN/connection design was required. The user asked about redundant attachment and requested renewed business-owner confirmation.

**Outcome:** Discovered asymmetric legacy dependencies and changed the migration requirements. This is a strong troubleshooting/design-review contribution. The recording does not show final integration VLAN implementation or stakeholder acceptance. Earlier remarks that the integration could be omitted or had not worked for years were superseded within the same meeting; do not preserve them as facts. Traffic activity also does not by itself establish business necessity.

### B. BGP route known at one hop but missing at the next

**Problem:** Management loopback routing was visible across an inter-data-center path, while legacy application and new-platform LAN prefixes were learned on an intermediate FortiGate but not present downstream. Successful tunnel/loopback access therefore did not prove application-subnet reachability.

**Work and attribution:** A colleague built a hop-by-hop route/policy matrix and isolated an advertisement/prefix-policy issue. The user participated in the review, clarified which networks were affected and used a subnet-summary calculator while the engineers discussed aggregate coverage and avoiding unrelated network ranges. Other engineers changed prefix policy and refreshed BGP/tunnel state while checking learned and advertised routes.

**Observed result:** At approximately 2:09:41 in RF-08, a colleague reported the two previously missing routes visible on the downstream FortiGate. The recorded repair belongs to that collaborative session, with execution attributed to the other engineers. Mirroring the change at another location and complete application-path acceptance were not shown. The user should not be credited with solely diagnosing or executing the BGP fix.

### C. Management traffic had a route but lacked the intended policy service/scope

**Problem:** Access through the intended central management path differed from access through the general corporate/VPN path. Initial routing suspicion narrowed when an existing static route was found. A relevant rule lacked standard HTTPS access and broader alternatives granted excessive scope.

**Personal work:** The user proposed a more specific rule by cloning an appropriate management rule, limiting services to SSH/HTTPS and constraining the destination to the replacement-firewall loopback range. They preferred a deliberate rule pattern over expanding a broad rule to all private networks. In the next session they restated and accepted ownership of the task.

**Outcome:** Defined a concrete management-policy change and its rationale. These meeting excerpts do not show the final rule push or successful management test. The user's separately confirmed broader policy migration remains completed work.

### D. Preserving legacy management after removing its original tunnels

**Problem:** Removing legacy tunnel paths could also remove the access path used by the management system before the migration was fully accepted.

**Personal work:** The user questioned the management destination, suggested a possible translation approach, recorded the required source/destination policy work and gathered per-site management-address requirements. A colleague tested an alternate management-address selection and observed a central-policy block; the team connected this to routing, policy and phase dependencies.

**Outcome:** Incorporated retained legacy management into cutover planning. No claim that the proposed translation was deployed or that the blocked path was fully repaired appears in these sessions.

### E. Ambiguous new-platform ticket referred to another environment

**Problem:** A sparse request linked a requirements sheet to an external-firewall change, but the user could not reconcile the requested location with the known regional tunnel path.

**Personal work:** Asked which traffic needed to cross which boundary, distinguished direct Internet egress from tunneled private traffic, reviewed existing platform-related rules with a colleague, and identified an additional platform deployment in a separate environment. This explained why the request could not be interpreted solely as regional-site egress.

**Outcome:** Clarified enough scope to continue investigating the ticket. Final policy implementation for that specific request is not shown. This supports requirements analysis and path scoping, not sole authorship of the entire environment.

### 30. Documentation, coordination, access workflows and technical leadership

The preparation transcript records the user reporting **release notes completed and approved for five sites**. It also shows editing rack-elevation documentation, obtaining the needed document-edit access, planning replacement placement/orientation, gathering live switch port maps and turning discussion into a reviewable migration plan. Release-note approval is not proof the user held regulatory approval authority or that all five production cutovers were complete.

The user coordinated shipping/label and remote-hands dependencies, raised resource/date conflicts, sought technical review before presentation to the wider team, and wanted application/system owners present for meaningful acceptance tests. They proposed access to a shipping workflow to reduce reliance on a single team; implementation of that proposal is not recorded. A discussed pickup of six firewalls and three trays remained a logistics plan in the February session, not an additional confirmed personal rack-and-ship accomplishment. The separately confirmed six-site hardware-refresh project remains P19.

Technical leadership here consists of review, sequencing, requirement clarification, constructive challenge, documentation and sharing a Cisco configuration example. No direct-report count, formal management title, budget authority or vendor/TAC ownership is inferred. These sessions show internal engineering collaboration; no new TAC case is established.

The earlier knowledge-transfer session, RF-03/RF-04, adds operational tooling detail:

- Configured/tested Devolutions Remote Desktop Manager session/vault use and Barracuda Network Access Client profiles; distinguished VPN transport, firewall management, SSH to core switches and RDP to jump systems.
- Tested VPN and core SSH access across five sites; a colleague confirmed that result near the end. RDP was still failing, with possible account/MFA mapping follow-up discussed. Do not claim a Duo repair from this record.
- Used Cisco interface/VLAN and neighbor/stack inspection during onboarding, in a two-member Catalyst 2960-XR context. This is hands-on CLI inspection and knowledge transfer, not proof of personally installing those stacks.
- Encountered VPN-client service/session-switching behavior and local service-permission constraints. No completed privileged service repair is shown.
- Described a separate lab-to-data-center HTTP connectivity investigation using absence of firewall logs and traceroute behavior to question routing, and consulted the security owner about the business need. This was an unresolved adjacent investigation, not a proved firewall fault or completed routing fix.

### 31. Follow-up quantification and attribution safeguards

| Measure | Preserved fact | Interpretation |
|---|---|---|
| Personally confirmed Cisco staging | Two initial sites | Reconciles statements in RF-09/RF-08 and captures across batches; repeated sources are not extra sites. |
| Per-site staging pattern | Six physical ports; two two-member LACP bundles | All six physical ports deliberately shut during preparation; not a measured active-bandwidth result. |
| Release documentation | Five sites, reported complete and approved | Personal documentary result; not five completed cutovers. |
| Variable reference | 49 entries: 38 legacy/site and 11 platform | Filled mapping evidence, not code/script count. |
| Two legacy-policy exports | 70 + 72 = 142 entries, including two denies | Source snapshot size; overlaps and shared rules prevent unique-migration totals. |
| Baseline port maps | Three snapshots with 116/118/117 records | Physical plus logical and management-interface rows; not user changed-port totals. |
| Access onboarding | Five sites with VPN/core SSH confirmed | RDP remained unresolved in that session. |
| Proposed failover coverage | Two origins × two active-firewall states | Four proposed combinations; no four-pass result. |
| Collaborative route repair | Two previously absent downstream routes reported visible | Other engineers executed repair; not two user-resolved incidents. |

No new evidence supports a savings percentage, outage reduction, availability SLA, project budget, final fleet cutover count or a total number of hardened rules.

### 32. Follow-up source register and review coverage

| ID | Sanitized source description | Review coverage |
|---|---|---|
| RF-01, RF-18 | Two legacy regional policy exports | All populated rows and worksheet structure parsed; rule/action/section counts reconciled. |
| RF-02 | Legacy dynamic rules and Linux repository consolidation | Complete populated workbook content; overlap with earlier evidence retained. |
| RF-03, RF-04 | Remote-access/network knowledge-transfer transcript and video | Complete substantive transcript reviewed; 11 sampled frames across a 1:01:09 recording. |
| RF-05 | Platform subnet-allocation workbook | All seven worksheets, populated cells and planning fields reviewed. Detailed in P20. |
| RF-06 | Second initial-site Cisco firewall-port staging capture | Full CLI, configuration/state and save output reviewed. |
| RF-07, RF-08 | Routing/cutover working-session video and transcript | Complete substantive transcript reviewed; 26 sampled frames across a 2:54:53 recording, including route/policy matrix, CLI, interface/rule and traffic screens. |
| RF-09, RF-10 | Two migration-preparation transcripts | Complete substantive text reviewed; personal and peer actions separated and later corrections retained. |
| RF-11–RF-13 | Three pre-staging core-interface snapshots | Every interface record parsed; states, roles and candidate staging ports compared. |
| RF-14 | February staging video | Failed attachment; unavailable and not reviewed. Matching transcript RF-15 was reviewed. |
| RF-15 | February staging working-session transcript | Complete substantive text reviewed; credential discussion and unrelated personal material excluded. |
| RF-16 | Filled variable reference | All 49 entries reviewed by role; original names/values excluded from portfolio. |
| RF-17 | Platform policy/change requirements worksheet | All populated requirements and clarification notes reviewed. Detailed in P20. |
| RF-19 | Additional platform VLAN/SVI/relay command file | Complete text reviewed; command intent is separate from operational-state output. |

The five transcript documents contain small participant/avatar images rather than useful embedded architecture diagrams. Videos were sampled for screen evidence; their audio was not independently retranscribed or watched continuously. The available text was reviewed for substantive technical content throughout. Original recordings, screenshots, account information, addressing, filenames and proprietary mappings are excluded from the deliverables.

The available batch adds meaningful route/policy and physical-dependency relationships for new conceptual portfolio diagrams. No new StorMagic software deployment, storage failover result or performance measurement is established by these working sessions. Prior P21 evidence and the user's confirmed architecture/deployment contribution remain intact.


---

### P16 — Barracuda-to-FortiGate migration: additional physical, routing and rollout detail

### Personal contribution and problem

The user personally reviewed existing Barracuda firewall rules for continuing necessity, tightened overly permissive access including any/any cases, and redeployed retained policy to FortiGate using FortiManager metavariables. Earlier records establish authored migration planning, switch staging and review, site-specific dependencies, policy/log analysis and collaborative route repair. The newly supplied note explicitly concerns Barracuda-to-FortiGate work; it should not be reassigned to the separate storage/application go-live because both appeared in the same upload batch.

### Five-site rollout and hardware scope

The note contains five site entries and ten appliance serial entries with FortiGate 80F model-prefix evidence, consistent with two appliance entries per site. A later captured HA status independently confirms an 80F cluster in this migration context. The serials are omitted. This scope is separate from the four FortiGate 71F appliances associated with another two-site firewall migration and from the four FortiGate 201G appliances in an OOBM design.

The planning dates include 10 March, 24 March, 7 April and 16 May, with one site unscheduled. The note does not supply a year. They remain target dates of unknown year, not inferred actual completion dates in 2025 or 2026. Four sites still needed port configuration at that planning snapshot; two initial rack-map/logistics tasks were tracked separately.

### Physical and Layer 2 work

The design uses two WAN access connections and four LAN connections, with two links per firewall in LACP bundles distributed across switch-stack members. This provides a concrete relationship between firewall redundancy and switch-member attachment. The note identifies a common WAN VLAN at four sites and an exception at one site, with standardization considered after cutover. That later standardization is a plan, not a completed result.

The user had already personally staged and verified switch connections at two initial sites in earlier evidence. The new note adds the physical rollout dependencies, but it does not prove installation or cutover at every site on the listed dates. Rack elevations, shipping, release/change work and site coordination were distributed across the team; do not assign every team logistics task solely to the user.

### Routing, policy and configuration dependencies

The existing default route was learned through Barracuda/OSPF. A static route toward FortiGate was considered for cutover. Barracuda tunnel-routing behavior required inspection in the legacy GUI. Legacy dynamic rules differed at three sites versus two, and a site-specific VPN-client dependency on TCP/UDP 691 was investigated rather than copied universally.

The plan used placeholder public/customer-subnet metavariable values to prevent premature route advertisement until the change window. This is evidence of sequencing route exposure, not permission to publish real customer ranges. Other staging tasks included pre-script/CLI provisioning, reserving loopbacks in Infoblox, applying the policy package and per-device metavariables, hostname and administrative-account cleanup, HA/WAN aliases and an optional post-configuration script.

The migration depended on checks of parallel WAN address space, Cloudflare/application testing, rack maps, release/Jira tasks and final routing. The October 21 clarification attributes the supplied provisioning templates and policy-hardening work to the author.

### Outcome boundaries

The overall inventory has direct evidence of performed migration and later environment rollouts. This note contributes staged design and dependencies, not a new quantified security-reduction result or proof that every listed migration date was met. Preserve specific successful route fixes and application tests from their own records; do not treat an incomplete planning checklist as a later failure or overwrite later completion evidence.
