# Project and case-study index

[Portfolio home](../README.md) · [Reading guide](../docs/REVIEW_GUIDE.md) · [Consolidation crosswalk](../docs/CONSOLIDATION_PLAN.md)

## Personal hands-on lab

**[Azure Network Security & Hybrid Networking Lab](AZURE_LAB/README.md)** — A 14-day personal lab with verified core transit, segmentation, private storage/managed identity and fault recovery, plus bounded optional modules and design-only hybrid topics.

## Numbered professional projects and workstreams

These **42 catalog identifiers** preserve the work-inventory taxonomy. They include completed efforts, partially completed changes, investigations, plans, and overlapping operational workstreams. They are **not** a claim of 42 independent successful deployments. Most status statements refer to the October 2026 source snapshot; read each case's limitations before quoting the outcome.

| ID | Project / workstream | Latest supported status in source |
|---|---|---|
| P01 | [Two-data-center PA-3440 Internet/VPN firewall refresh](01-firewall-hardware-refresh/README.md) | Completed with zero downtime; separate from PA-3200/PA-5400 refresh |
| P02 | [Local configuration reconciliation into Panorama](02-panorama-configuration-reconciliation/README.md) | Completed; zero downtime reported |
| P03 | [Management readdressing and F5 HA recovery](03-management-plane-migration/README.md) | Completed phase; manager re-IP remains separate |
| P04 | [Two-site out-of-band management redesign](04-oobm-network-redesign/README.md) | Design / procurement; not deployed |
| P05 | [Prisma Browser and Explicit Proxy delivery](05-prisma-browser-explicit-proxy/README.md) | Core delivery completed; hardening follow-up |
| P06 | [Browser-mediated contractor RDP](06-browser-rdp-access/README.md) | Implemented and tested |
| P07 | [F5 WAF request rejection and logging](07-f5-waf-http-diagnostics/README.md) | Resolved application-format incident |
| P08 | [Prisma Explicit Proxy egress discovery](08-prisma-egress-api/README.md) | API execution and sample verification completed |
| P09 | [Administrative RADIUS transition and fallback](09-radius-authentication-transition/README.md) | Configured and tested |
| P10 | [Reusable FortiManager policy and Central NAT compatibility](10-fortimanager-policy-governance/README.md) | Compatibility issue resolved |
| P11 | [Prisma GENEVE change assessment and transition](11-prisma-geneve-transition/README.md) | Transition later reported completed |
| P12 | [F5OS upgrade, authentication and optic recovery](12-f5os-upgrade-recovery/README.md) | Rollback, retry and link recovery completed |
| P13 | [Temporary intercompany VPN and route propagation](13-intercompany-vpn-integration/README.md) | Connectivity delivered; later phases bounded |
| P14 | [Panorama cleanup and ordered Expedition merge scripting](14-panorama-cleanup-scripting/README.md) | Completed cleanup; recurring governance continues |
| P15 | [Multi-phase GlobalProtect / Entra tenant migration](15-vpn-identity-tenant-migration/README.md) | Completed after IGT Entra/Everi AD group synchronization; earlier rollback documented |
| P16 | [Regional Barracuda-to-FortiGate migration](16-barracuda-fortigate-migration/README.md) | Performed migration and hardening; acceptance limits |
| P17 | [Application networking lab and field-service training](17-application-training-lab/README.md) | Lab built; training delivered |
| P18 | [Two-site SonicWall-to-FortiGate migration](18-sonicwall-fortigate-migration/README.md) | Completed personal migration |
| P19 | [Six-site network hardware refresh delivery](19-six-site-hardware-refresh/README.md) | Personal delivery confirmed across six sites |
| P20 | [Regional container-platform network rollout](20-container-platform-network-rollout/README.md) | Network design delivered; five-region rollout reported |
| P21 | [Storage, database and management network segmentation](21-storage-application-network/README.md) | Architecture and network deployment confirmed |
| P22 | [Application and API networking across QA, UAT and production](22-application-api-network/README.md) | Go-live and environment testing confirmed; later additions open |
| P23 | [FortiGate-managed FortiSwitch lab builds](23-fortiswitch-lab-builds/README.md) | Two lab contexts completed |
| P24 | [Panorama capacity, cloud-log recovery and forwarding diagnostics](24-panorama-logging-recovery/README.md) | Expansion/recovery completed; TCP loss investigation open |
| P25 | [Prisma DLP/CASB and access-agent onboarding](25-dlp-casb-onboarding/README.md) | Participation / pilot planning; rollout unverified |
| P26 | [Advanced Routing Engine migration assessment](26-advanced-routing-engine-assessment/README.md) | Assessment / plan; no production conversion proven |
| P27 | [Palo Alto rule-creation curriculum and training](27-network-policy-training/README.md) | Personally developed and delivered |
| P28 | [Panorama log-rate measurement and automation](28-log-rate-measurement/README.md) | Author-confirmed measurement work; final collector artifact missing |
| P29 | [Nexus-to-ESXi ARP/MAC path investigation](29-layer2-path-tracing/README.md) | Investigation documented; closure missing |
| P30 | [Remote-access architecture with constrained addressing](30-remote-access-architecture/README.md) | Requirements / investigation; acceptance missing |
| P31 | [Five-site emergency FortiOS maintenance](31-emergency-fortios-maintenance/README.md) | Completion reported; final version evidence incomplete |
| P32 | [Two-site strategic spare inventory and order planning](32-strategic-spares/README.md) | Data-center inventories complete; separate order open |
| P33 | [Hybrid-cloud and application-network integrations](33-hybrid-cloud-integrations/README.md) | Recurring workstream; record-specific outcomes |
| P34 | [Cross-platform connectivity troubleshooting](34-connectivity-troubleshooting/README.md) | Mixed resolved, partial and open cases |
| P35 | [Monitoring and log-transport network integration](35-monitoring-log-transport/README.md) | Mixed implementation and requested work |
| P36 | [Identity, certificate and administrative-access dependencies](36-identity-certificates-dns/README.md) | Recurring workstream; scoped outcomes |
| P37 | [Security-control and authorized assessment enablement](37-security-control-integration/README.md) | Mixed implemented controls and request scope |
| P38 | [Five-site FortiManager migration plan](38-fortimanager-migration-plan/README.md) | Created and personally assigned; completion unverified |
| P39 | [Network software and content lifecycle](39-network-software-lifecycle/README.md) | Recurring maintenance; record-specific completion |
| P40 | [Dependency-aware decommissioning and restoration](40-decommissioning-restoration/README.md) | Recurring operations; reversals preserved |
| P41 | [Hosted-firewall physical and cross-Panorama migration](41-hosted-firewall-manager-migration/README.md) | Migration supported; overlapping cleanup work |
| P42 | [Nexus NX-OS ISSU qualification](42-nexus-issu-program/README.md) | Planning/qualification only; production upgrades unverified |

## Additional and archived engineering narratives

Four high-confidence overlapping cases (firewall cutover, container networking, storage and training lab) have been **consolidated into P18/P20/P21/P17**. Their original files and examples are preserved in the publicly viewable `Archived@/pre-consolidation/` folder. Remaining independent cases are still available below. Do not add archived and current outcomes as if they were independent implementations.

| Additional case study | Related numbered case / note |
|---|---|
| [Two-site firewall replacement](../Archived@/pre-consolidation/projects/two-site-firewall-replacement/README.md) | Consolidated into P18; archived cutover/acceptance detail |
| [Container-platform network](../Archived@/pre-consolidation/projects/container-platform-network/README.md) | Consolidated into P20; archived four-origin test detail |
| [Segmented storage network](../Archived@/pre-consolidation/projects/segmented-storage-network/README.md) | Consolidated into P21; archived L2/L3 and port detail |
| [Field-services training lab](../Archived@/pre-consolidation/projects/field-services-network-lab/README.md) | Consolidated into P17; archived training and swap detail |
| [Application delivery through DNS, firewalls and F5](application-delivery-waf/README.md) | Related technical troubleshooting; do not conflate Agentic AP and BeOnPay validation |
| [Remote-access identity cutover](remote-access-identity-cutover/README.md) | A cutover phase of completed P15 multi-phase migration, not another independent project |
| [Voice firewall discovery](voice-firewall-discovery/README.md) | Distinct case; retain for its firewall-log-based discovery methodology |
| [Enterprise access and wireless](enterprise-access-and-wireless/README.md) | Distinct operational scope; retain separate ClearPass and wireless counts |

## Legacy summaries needing reconciliation

- [Palo Alto data-center PA-3200-to-PA-5400 refresh](palo-alto-datacenter-refresh/README.md): **separate, successfully completed zero-downtime project**. P01 documents the distinct PA-3440 replacement program.
- [Firewall policy cleanup](firewall-policy-cleanup/README.md): the 2,000-rule scripted P14 effort was **within** the approximately 10,000-rule review program. Never add the counts.

## Deeper supporting material

[Selected engineering-case index](../Archived@/pre-consolidation/projects/engineering-case-studies.md) · [Evidence rules](../docs/EVIDENCE.md) · [Documentation gaps](../docs/DOCUMENTATION_GAPS.md) · [Skills matrix](../docs/SKILLS_INDEX.md)

**Editorial rule:** For each project, lead with the problem, personal contribution, supported outcome, architecture and validation. Keep detailed runbooks, original sanitized scripts and evidence notes as expandable supporting material rather than repeating the same narrative in every file.
