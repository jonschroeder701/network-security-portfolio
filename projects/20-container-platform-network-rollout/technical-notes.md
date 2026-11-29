# P20 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Network design delivered; five-region rollout reported. Network design and implementation are supported by active VLAN/SVI snapshots, with a later update reporting five regional environments exclusively on the new platform. Kubernetes/software installation and every individual requirement’s acceptance are not implied.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P20 TKG network design and go-live

### 1. Project, ownership, problem and outcome

**Personal contribution, directly confirmed:** Designed additional VLANs, subnets, routing and firewall rules for a new TKG product's go-live in existing distributed application environments. This is personal network architecture/design work. The user also personally implemented policy migration from Barracuda to FortiGate using FortiManager metavariables, a related but separately tracked project (P16).

**Problem being solved:** Enable a new container-platform application stack alongside legacy services, give management and workload components suitable network segments and routed connectivity, expose approved ingress, and permit required administration, registries, cloud services, logging and partner integrations without retaining unrestricted legacy access.

**Technology supported by the supplied artifacts:** TKG, Kubernetes API connectivity, NSX ALB/AVI management, Cisco VLANs/SVIs/trunks, DHCP relay, FortiGate/FortiManager policy and objects, Barracuda source-policy/NAT semantics, Cloudflare origin steering, nginx ingress, HAProxy in the legacy path, VMware/Tanzu management-service dependencies, Azure Container Registry private endpoints by FQDN reference, Azure Files requirements, AWS/S3/reporting requirements, Quay, Red Hat/Ansible service dependencies, Microsoft Container Registry, GitHub, Wavefront, Loggly and Opsgenie.

**Outcome and scale:** The user confirms designing the network for go-live. A network-reference workbook maps platform subnet roles across five regional columns and a central/hub column; three populated core snapshots show the six platform SVIs up/up. Three populated VLAN tables show corresponding platform VLANs active. That is concrete configuration/state evidence, not merely a proposed drawing. The batch does not establish five completed platform go-lives, a Kubernetes cluster count, capacity/throughput, application acceptance at every site, or ownership of container-platform installation.

### 2. Segmentation and addressing design

The reference workbook and rule worksheets distinguish six platform network roles consistently enough to preserve as a reusable design pattern:

| Network role | Preserved engineering purpose | Evidence boundary |
|---|---|---|
| NSX ALB / AVI management | Separate management addressing for application-delivery infrastructure supporting the new platform. | Network-role design and active VLAN/SVI evidence; installation/configuration of AVI controllers is not established. |
| TKG management nodes | Network for platform management nodes; node-related infrastructure and external dependencies appear in the rule matrix. | Captured Cisco SVI includes two DHCP helper targets. DHCP-server deployment is not established. |
| TKG management data/services | Distinct service/data addressing used alongside management nodes. | Preserve source semantics; do not relabel as a Kubernetes pod/service CIDR or CNI network without confirmation. |
| TKG cluster VIPs | Separate VIP role consumed by API/administration and rule mappings. | It is distinct from the management/workload network roles; exact VIP realization and allocation mechanism are not documented. |
| TKG workload nodes | Workload node addressing with its own routed SVI. | Captured Cisco SVI includes two DHCP helper targets. |
| TKG workload data/services | Separate workload service/data role represented in subnet tables and policy. | Do not infer overlay encapsulation, CNI choice, BGP load-balancer integration or pod-address management. |

Related but separately preserved roles include database/Cassandra, new systems management, legacy application servers, legacy database nodes, administrator systems, site-summary networks, central mapped networks and unused/reserved subnet allocations. Storage roles are detailed under P21.

The user-authored workbook includes gateway/mask/network/broadcast/usable-range planning fields, public ingress/NAT mappings, legacy/new origin addresses, internal directory/DNS/NTP dependencies and FortiManager metavariable mappings. Actual addressing values and circuit identifiers are not reproduced.

One older row says a database subnet was not yet on switches while a later set of switch snapshots contains the new database SVI. Preserve this as successive/inconsistent working documentation; do not erase the later observed configuration or assume every older row is current.

### 3. Routing, switching and DHCP evidence

Three core-interface snapshots show **six platform SVIs per captured site, all up/up**: **18 platform interface observations** across three snapshots. The same snapshots also show new database and systems-management SVIs up/up, which are tracked under P21. These are repeated role instances, not 18 different kinds of networks.

Each of the three captured sites has two DHCP helper-address statements on the management-node SVI and two on the workload-node SVI: **12 helper statements across six node SVIs**. These are relay statements; they are not 12 distinct DHCP servers, and they do not identify the user as the DHCP-platform owner. Exact targets are omitted.

Cisco interface descriptions at two sites repeat a management-node label on multiple distinct SVI roles. Role interpretation is reconciled against the VLAN table and subnet matrix. Do not infer that the repeated description collapses the six roles into one network, or invent a description-correction task the user did not report.

The surrounding environment retains core-switch routing and integrates with the replacement FortiGate through aggregate/trunk and routed transit dependencies. The migration plans require route changes, BGP/HA checks and removal of stale legacy routing/PBR where applicable. VLAN separation alone does not prove every inter-VLAN path traverses a firewall or has a default-deny policy; the supplied snapshots are not a complete security-path audit.

### 4. Policy design and application dependency translation

The six-sheet rule workbook preserves distinct policy dimensions: source network role, destination object/group or service endpoint, protocol/service, connection/NAT behavior, functional owner and outstanding question. Multirow source/destination lists belong to one logical rule family; they are not separate deployed rules.

| Requirement family | Engineering detail preserved | Status interpretation |
|---|---|---|
| Container/platform repositories | Management/workload/VIP/admin roles appear as sources for approved registries and repositories; HTTPS is a primary service. | Captured target requirements; some provider groups remain broad and require their own scope review. |
| Microsoft container registry | Management and workload nodes require HTTPS to the public registry. | Network dependency, not registry administration. |
| Tanzu management service | Multiple platform roles require access to management-service endpoints; source matrix includes SSH, HTTP and HTTPS. | Historical requirement list, not a current vendor recommendation that every listed service remains needed. |
| Private Azure registry access | Private-link-formatted Azure registry FQDNs, original-source/private routing intent and management/workload/admin source roles. | Network integration evidence; not proof the user created Azure Private Endpoints, ACR or private DNS zones. |
| GitHub / software delivery | SSH and/or HTTPS requirements from selected platform/admin roles. | Egress-policy scope; no inference of CI/CD pipeline or application-code authorship. |
| Kubernetes administration | Central/utility/admin sources toward the cluster VIP role using HTTPS and the Kubernetes API service (TCP 6443 in the source). | Firewall and routing requirements; no proof of cluster RBAC, control-plane or etcd administration. |
| Database administration | Utility/central access to Cassandra management/client services. | Network-policy support; no claim of database-cluster deployment or query tuning. |
| Monitoring | Platform management/workload roles toward Wavefront over HTTPS. | Dependency configuration/review, distinct from dashboard authoring or collector administration. |
| Public application ingress | Cloudflare/public origin path, firewall VIP translation and nginx ingress for the new platform; legacy HAProxy paths coexist during migration. | Source explicitly flags legacy source-plus-destination NAT semantics for reconciliation on FortiGate. Exact final NAT behavior is not supplied for every flow. |
| Remote administrator access | Remote-access/central mapped sources toward the platform VIP/API role. | Network authorization and routing scope, not proof the user designed identity federation for Kubernetes. |

The central/hub worksheet maps five FortiManager variable roles into corresponding source objects/rule families. It separates management-node, management service/VIP, workload-node, workload service/VIP and cluster-VIP roles. A comment explicitly warns that source naming and FortiManager terminology differ. Preserve this as cross-platform mapping complexity.

### 5. Requirements that remained pending in the worksheet snapshot

A separate section explicitly says the listed rules still require implementation for production platform services and should be reviewed with DevOps. The nine requirement families are:

1. Container logging to Loggly over HTTPS.
2. Azure file-share access over SMB, including an open question about cloud-side allowlisting.
3. A cloud-hosted reporting service over SSH/SFTP.
4. Site-specific external partner access, normally HTTPS with possible exceptions.
5. External application analytics access.
6. AWS object-storage access for application content/listing dependencies.
7. Central support tooling to internal application services, with an open question about SSH.
8. Central support tooling to NAS content shares over SFTP and a question about the NAS dependency after legacy retirement.
9. Alerting-service access over HTTPS.

These are useful examples of requirements discovery, owner coordination and security scoping. Do not present all nine as individually completed solely because the broader go-live design and migration implementation are confirmed. Proprietary service names, internal service ports, partner endpoints and account-specific cloud identifiers are excluded.

### 6. Cloudflare go-live coordination and visibility

Migration plans separate management-path transition from application-origin cutover. They coordinate legacy-origin draining, active-session checks, FortiManager VIP/metavariable changes, public-address ownership, default-route changes, preservation of external source-NAT identity, staged Cloudflare weighting and DevOps validation before the second leg.

In the supplied walkthrough the user asks how DNS records map to load balancing, identifies coexistence of legacy and new-platform origins, refers to migration weighting, requests a no-change inspection of a pool and identifies a new-platform-only 50/50 arrangement. They distinguish Cloudflare steering from Wavefront monitoring and seek network-team access to the right dashboards. The colleague controls the demonstration; it is not evidence the user created the displayed records or pools.

The user identifies missing central forwarding of environment firewall logs and proposes correlating a live DevOps reproduction with local logs. This is concrete troubleshooting planning based on an observed visibility limitation. The follow-up test, forwarding repair and any partner-rule fix are not recorded.

### 7. Platform traffic capture: what it shows

RG-18 contains **1,290 forward traffic records** during an approximately **19-minute** device-time window. The capture contains **570 distinct source address values, two distinct destination address values and 927 distinct session-ID values**. All records are TCP destination port 443 under one policy, with positive counters in both directions. Actions include accept, close, client reset and server reset.

These are newly calculated properties of the supplied capture. The source values are not reproduced, and 570 source addresses must not become a user/customer/device-count accomplishment. There is no deny action or hostname field in the export. It corroborates traffic through a configured rule during the captured interval but does not demonstrate application success for every session, policy completeness, peak capacity, zero downtime or a resolved incident. Repeated session IDs mean records cannot be treated as independent completed sessions.

The three broader HTTPS exports and partner worksheet provide a second evidence set for allowlist analysis, described in the migration addendum. They cover different windows and flows and must not be merged into a single performance benchmark.

### 8. Architecture, documentation and collaboration

The user-authored reference workbook connects site addressing, core-switch state, VLAN roles, rack layouts, firewall objects, public-origin mappings, provider dependencies and central-service requirements. The rule worksheets connect technical flow requirements with functional owner review and deletion/consolidation decisions. Together with the direct user statement, this supports personal network design and practical translation into switching/routing/firewall requirements.

Cross-team work involves network engineering, DevOps, systems teams, application/support owners and security-tooling stakeholders. Cloudflare/Wavefront access requests and live-test coordination show effort to make application validation available to the network team. Formal managerial authority, application ownership, software engineering and cloud-resource provisioning are not inferred.

The Visio source is an unfinished working artifact: seven pages, one partly populated and six title/credit placeholders. The first page mixes some firewall/core elements with apparent remnants from a different training-lab template. No completed Azure design or seven-site topology can be extracted from that alone. Newly reconstructed diagrams use the workbook/configuration relationships and are labeled conceptual.

### 9. Resume-relevant categories and precise boundaries

| Category | Experience to preserve |
|---|---|
| Network engineering / routing and switching | Personal VLAN/subnet/routing design, routed Cisco SVI implementation evidence, trunk/core integration and DHCP relay dependencies. |
| Network security / firewall engineering | Role-based source/destination/service mapping, public ingress/NAT design questions, restricted egress, administrative/API connectivity and FortiManager variable mapping. |
| Architecture/design | Separate platform management, service/data, VIP and workload roles; legacy/new coexistence; application ingress and central/cloud dependencies. |
| Cloud networking | Network access to Azure registry/private-link endpoints, Azure Files and AWS/S3/reporting dependencies. Cloud resource deployment is not established. |
| DNS/DHCP/IPAM | Address planning fields, DNS dependencies, relay configuration, public origin/DNS relationships and documented loopback reservation tasks. |
| Monitoring/logging | Wavefront dashboard use/access coordination, Loggly requirements, traffic-log evidence and explicit recognition of centralized logging gaps. |
| Automation/configuration management | Personally used FortiManager metavariables for the related policy migration; documented reusable role mapping. No new historical Python/Ansible/Terraform/API authorship established. |
| Leadership/cross-team work | Requirement review with DevOps and service owners, migration communication, application validation coordination and access enablement requests. |
| Tools/platforms | Cisco CLI, FortiGate, FortiManager, Barracuda, Cloudflare, Wavefront, spreadsheet-based policy/address documentation and Visio working diagrams. |

### 10. Sources, quantification and future handoff

Confirmed useful scale: six distinct platform network roles; five regional design columns plus central/hub references; three sites with captured active platform VLANs/SVIs; 18 platform SVI observations; 12 DHCP helper statements on six node SVIs; a 1,290-record platform traffic sample. These measure design/evidence scope, not fleet acceptance or business improvement.



---

### P20 follow-up allocation and requirements evidence

### 11. Follow-up subnet-plan detail and implementation evidence

Updated 25 September 2026. The user's personal design of additional VLANs, subnets, routing and firewall rules remains directly confirmed. The follow-up workbook, RF-05, adds allocation structure; its document properties credit a colleague, so it must not be described as a workbook authored by the user.

The workbook contains seven populated worksheets: an overall allocation table and six detailed environment sheets. The overall plan has **12 allocation slots**, each a **/22**: one test environment, five regional environments and six unassigned future slots. This is not evidence of 12 deployed sites or six production environments.

Each of the six detailed allocations contains one **/24 reserved for a future virtual-machine refresh** and six **/25 platform-role networks**. Together those blocks occupy the /22 allocation. The /22 table lists 1,022 usable addresses as an unsplit block; that number must not be presented as actual aggregate usable host capacity after subdivision. The /24 and /25 rows list 254 and 126 usable addresses respectively. No utilization, workload capacity or growth forecast is supplied.

| Role within a detailed allocation | Planned prefix length | Detail preserved |
|---|---:|---|
| Reserved virtual-machine refresh | /24 | Capacity reservation, not proof of a completed refresh. |
| AVI / NSX ALB management | /25 | Separate management role. |
| TKG management nodes | /25 | Node network, with relay intent in the command evidence. |
| TKG management data/services | /25 | Preserve the source's service/data wording; not proof of Kubernetes pod/service CIDR design. |
| TKG cluster VIPs | /25 | Dedicated VIP role. |
| TKG workload nodes | /25 | Separate workload node network, with relay intent. |
| TKG workload data/services | /25 | Separate service/data role. |

The six detailed tabs therefore describe **42 allocations**, comprising six reserved blocks and 36 platform-role instances. These are planning entries, not 42 live VLANs. Production tabs contain VLAN and gateway fields. DHCP-pool and NSX ALB IPAM-pool columns are blank; their existence as headings does not establish those systems were configured. One tab includes six virtual-machine port-group names as an infrastructure handoff reference, without proving the user created the port groups or installed NSX ALB.

One older reserved-network note refers to a database role that differs from later database/storage design records. Keep the earlier planning state separate from later P21 configuration evidence. Do not invent a renumbering incident or treat the reserved /24 as necessarily identical to the later storage database network.

RF-19 adds a complete Cisco command example for another regional environment: VTP transparent mode, six VLAN definitions, six addressed SVIs and two helper targets each on the management-node and workload-node SVIs, totaling four helper statements. It shows configuration intent, without command-response or up/up verification. It is therefore additional implementation detail, **not a fourth independently confirmed active site**. Earlier evidence of 18 up/up platform SVIs across three snapshots and 12 helper statements across those snapshots remains unchanged; the new command file must not be added blindly to those measured-state counts.

Repeated management-node interface descriptions appear on several distinct SVI roles in the command file. The VLAN/subnet plan clarifies the roles. No description-cleanup accomplishment is inferred.

### 12. Requirements clarifications and cloud/application boundary work

RF-17 preserves **10 primary platform requirement families** and a separate nine-family follow-up section. These are logical requirements, not 19 newly deployed or unique firewall rules. The primary families cover platform repositories, a public container registry, Tanzu management services, private Azure registry access, GitHub/software delivery, platform utility administration, database utility administration, monitoring, remote administration and public ingress. They overlap the prior workbook and should not be counted twice.

Two notes refine the earlier open questions in section 5:

- **Central support tooling to internal services:** DevOps handles the ingress configuration. The network action identified in this worksheet is adding the central support-tool source to an existing allowed rule; it explicitly says no firewall service-port changes are required for that item. This identifies an ownership boundary and a narrower requirement, not proof that the final source-object update was committed.
- **Central support tooling to NAS over SFTP:** The note says to retain the existing rule and that no change is required because of TKG. This supersedes the earlier uncertainty about whether the NAS dependency remains. It is a retention decision, not a newly built SFTP integration.

Other follow-up requirements still lack item-specific completion evidence in this worksheet: cloud file shares, cloud reporting, partner services, logging, analytics, object storage and alerting. The user's completed overall design and policy-migration statements do not by themselves establish acceptance of each individual worksheet row.

Historical requirement variants differ in service lists, including SSH/HTTPS entries for some repository/management families. Preserve them as source-specific requirements rather than a current vendor-recommended port list. The public portfolio uses generic approved-service roles and omits proprietary application mappings.

The March working session also adds personal requirements-analysis detail. The user received a sparse external-firewall request and questioned how it related to existing regional-site traffic paths. With a colleague, they inspected existing platform rules and recognized another deployment in a separate environment. This helped distinguish local egress, inter-environment traffic and the correct policy boundary. The specific ticket's final implementation is not recorded.

Cloud work supported by this evidence remains **cloud-network dependency integration**: private-registry endpoint references, cloud reporting/file/object-storage connectivity, source/destination/NAT interpretation and requirements clarification. Do not infer Azure tenant administration, VNet/VPC construction, private-endpoint deployment, Kubernetes installation, NSX controller administration, registry ownership, Terraform or CI/CD authorship from these rows.

### 13. Routing, validation strategy and cross-team design contribution

The user's platform design occurred while legacy applications and new network roles coexisted. The firewall migration therefore had to carry both legacy and new-platform LAN prefixes through a multi-hop management/central-services path. In a recorded working session, other engineers repaired BGP prefix-policy propagation and reported two missing routes visible downstream. The user participated and used a summary calculator. This is collaborative routing review supporting the platform; sole BGP-repair authorship is not established.

The user helped develop a phased origin-cutover plan and specifically requested independent tests for Cloudflare origin selection and firewall HA state. The discussion contemplated both origins with each active firewall: four combinations. They also wanted testing of the broader rule-dependent application/infrastructure functions, with selective retesting after an ingress-only change. These are personally proposed validation and process improvements, not recorded completed failover tests.

The practical design responsibilities now supported in more detail include:

- Separating management, nodes, service/data and VIP roles while reserving address space for later change.
- Translating allocation plans into Cisco VLAN/SVI/relay intent and checking actual state separately.
- Coordinating core routing, overlay route propagation, public ingress, NAT ownership and security policy as different dependencies.
- Identifying which changes belong to networking versus DevOps or application owners.
- Questioning incomplete tickets and existing naming rather than assuming a reference is the intended deployment.
- Designing acceptance around both network behavior and application-owner evidence.

There is no new StorMagic software configuration or acceptance evidence in this subset. The storage/database network roles remain covered by P21 and its existing configuration sources.

### 14. Follow-up evidence sources and bounded counts

| Source | Contribution |
|---|---|
| RF-05 | Author-supplied seven-sheet plan (ownership confirmed October 21): 12 /22 slots, one lab plus five assigned regional allocations and six future slots; six detailed tabs each with one reserved /24 and six /25 roles. |
| RF-19 | Additional command intent for six VLANs/SVIs and four relay statements; no operational-state output. |
| RF-17 | Ten primary requirement families and nine follow-up families; ownership/source-scope and NAS-retention clarifications. |
| RF-01/RF-18 | Legacy policy context, including platform rules and NAT distinctions; not additional platform deployment counts. |
| RF-08/RF-09/RF-10 | Requirements clarification, retained-routing complexity, switch staging and proposed test sequencing; detailed speaker attribution is preserved in P16 sections 24–32. |
| Direct user clarification | Personal network design for go-live and related FortiManager policy redeployment. |

No additional operational site count, container/VM count, utilization measure, measured failover, cloud infrastructure build or scripting authorship should be inferred from these additions.


---

### P16 Firewall migration and P20 platform outcome

The repeated February session retains six author-supplied FortiManager template domains: interface/zone, routing, VPN, SD-WAN, system and authentication. Dependency order, aggregates/VLANs, loopback/router-ID variables, community/route maps, four tunnel definitions over two WAN links, six SD-WAN members, health/route-tag behavior and management-service routing were reviewed. The user clarified ADOM/VDOM scope, provisioning versus policy delivery, variables/defaults, naming and release/shipping identity requirements, while coordinating another lab obligation.

The session ended with planned hardware/template validation. FortiAnalyzer onboarding and centralized authentication were not proven operational there. Re-uploading the session does not create six additional templates. The October 21 clarification controls ownership attribution. Personal policy necessity review, security tightening and FortiManager metavariable-based redeployment remain directly user-confirmed.

Later archive work includes platform security-agent access, workload-VIP SFTP, cloud/registry/DNS reachability, application routes and partner policies. Some were tested; the latest partner entries report implementation with requester testing unavailable. One maintenance effort explicitly assigns ticket/communication/validation work to the user and upgrade execution to a colleague.

A later first-person update reports all five regional application environments running exclusively on the new platform. This supersedes the earlier lack of five-environment go-live proof. The user's VLAN/subnet/routing/firewall design remains the personal contribution; application/platform migration was a team outcome. It does not establish sole Kubernetes administration or retirement of every legacy firewall.
