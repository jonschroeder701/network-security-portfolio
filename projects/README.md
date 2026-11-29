# Project index

[Portfolio overview](../README.md) · [Recommended reading](../docs/REVIEW_GUIDE.md) · [Remaining evidence](../docs/DOCUMENTATION_GAPS.md)

The 41 IDs preserve the inventory taxonomy. P33–P41 include recurring workstreams, and several projects overlap; this is not a claim of 41 unrelated completed implementations.

| ID | Project / workstream | Latest supported status |
|---|---|---|
| P01 | [Two-data-center Internet and VPN firewall refresh](01-firewall-hardware-refresh/README.md) | Completed; follow-up failover confirmed |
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
| P15 | [VPN identity-tenant migration and fallback](15-vpn-identity-tenant-migration/README.md) | Specific fixes completed; target migration deferred |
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

## October 21 documentation expansion

- [Ownership clarification](../docs/OWNERSHIP.md) applies to supplied work and source artifacts.
- [Diagram atlas](../docs/DIAGRAM_ATLAS.md) includes a rendered SVG and editable source for every project.
- [Documentation coverage](../docs/DOCUMENTATION_COVERAGE.md) maps every project to its documents and diagrams.
- [Nexus ISSU program](../projects/42-nexus-issu-program/README.md) is newly included as a planning project.
