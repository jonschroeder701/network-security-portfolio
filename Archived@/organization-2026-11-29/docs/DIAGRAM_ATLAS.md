# Diagram atlas

Every diagram is a sanitized reconstruction from supplied evidence. Dashed relationships mark conditional, diagnostic, management or fallback relationships as labeled; they do not universally mean a physical backup link. Read each diagram explanation and project status.

[Project coverage](DOCUMENTATION_COVERAGE.md) · [Ownership](OWNERSHIP.md)

## Project diagrams

## P01 — Two-data-center Internet and VPN firewall refresh

**Status:** Completed; follow-up failover confirmed.

### Architecture

![P01 architecture](../projects/01-firewall-hardware-refresh/architecture.svg)

[Explanation](../projects/01-firewall-hardware-refresh/architecture.md) · [Mermaid](../projects/01-firewall-hardware-refresh/architecture.mmd) · [Graphviz](../projects/01-firewall-hardware-refresh/architecture.dot)

## P02 — Local configuration reconciliation into Panorama

**Status:** Completed; zero downtime reported.

### Architecture

![P02 architecture](../projects/02-panorama-configuration-reconciliation/architecture.svg)

[Explanation](../projects/02-panorama-configuration-reconciliation/architecture.md) · [Mermaid](../projects/02-panorama-configuration-reconciliation/architecture.mmd) · [Graphviz](../projects/02-panorama-configuration-reconciliation/architecture.dot)

## P03 — Management readdressing and F5 HA recovery

**Status:** Completed phase; manager re-IP remains separate.

### Architecture

![P03 architecture](../projects/03-management-plane-migration/architecture.svg)

[Explanation](../projects/03-management-plane-migration/architecture.md) · [Mermaid](../projects/03-management-plane-migration/architecture.mmd) · [Graphviz](../projects/03-management-plane-migration/architecture.dot)

## P04 — Two-site out-of-band management redesign

**Status:** Design / procurement; not deployed.

### Architecture

![P04 architecture](../projects/04-oobm-network-redesign/architecture.svg)

[Explanation](../projects/04-oobm-network-redesign/architecture.md) · [Mermaid](../projects/04-oobm-network-redesign/architecture.mmd) · [Graphviz](../projects/04-oobm-network-redesign/architecture.dot)

### Routing Ownership

![P04 routing-ownership](../projects/04-oobm-network-redesign/routing-ownership.svg)

[Explanation](../projects/04-oobm-network-redesign/routing-ownership.md) · [Mermaid](../projects/04-oobm-network-redesign/routing-ownership.mmd) · [Graphviz](../projects/04-oobm-network-redesign/routing-ownership.dot)

## P05 — Prisma Browser and Explicit Proxy delivery

**Status:** Core delivery completed; hardening follow-up.

### Architecture

![P05 architecture](../projects/05-prisma-browser-explicit-proxy/architecture.svg)

[Explanation](../projects/05-prisma-browser-explicit-proxy/architecture.md) · [Mermaid](../projects/05-prisma-browser-explicit-proxy/architecture.mmd) · [Graphviz](../projects/05-prisma-browser-explicit-proxy/architecture.dot)

## P06 — Browser-mediated contractor RDP

**Status:** Implemented and tested.

### Architecture

![P06 architecture](../projects/06-browser-rdp-access/architecture.svg)

[Explanation](../projects/06-browser-rdp-access/architecture.md) · [Mermaid](../projects/06-browser-rdp-access/architecture.mmd) · [Graphviz](../projects/06-browser-rdp-access/architecture.dot)

## P07 — F5 WAF request rejection and logging

**Status:** Resolved application-format incident.

### Architecture

![P07 architecture](../projects/07-f5-waf-http-diagnostics/architecture.svg)

[Explanation](../projects/07-f5-waf-http-diagnostics/architecture.md) · [Mermaid](../projects/07-f5-waf-http-diagnostics/architecture.mmd) · [Graphviz](../projects/07-f5-waf-http-diagnostics/architecture.dot)

## P08 — Prisma Explicit Proxy egress discovery

**Status:** API execution and sample verification completed.

### Architecture

![P08 architecture](../projects/08-prisma-egress-api/architecture.svg)

[Explanation](../projects/08-prisma-egress-api/architecture.md) · [Mermaid](../projects/08-prisma-egress-api/architecture.mmd) · [Graphviz](../projects/08-prisma-egress-api/architecture.dot)

## P09 — Administrative RADIUS transition and fallback

**Status:** Configured and tested.

### Architecture

![P09 architecture](../projects/09-radius-authentication-transition/architecture.svg)

[Explanation](../projects/09-radius-authentication-transition/architecture.md) · [Mermaid](../projects/09-radius-authentication-transition/architecture.mmd) · [Graphviz](../projects/09-radius-authentication-transition/architecture.dot)

## P10 — Reusable FortiManager policy and Central NAT compatibility

**Status:** Compatibility issue resolved.

### Architecture

![P10 architecture](../projects/10-fortimanager-policy-governance/architecture.svg)

[Explanation](../projects/10-fortimanager-policy-governance/architecture.md) · [Mermaid](../projects/10-fortimanager-policy-governance/architecture.mmd) · [Graphviz](../projects/10-fortimanager-policy-governance/architecture.dot)

## P11 — Prisma GENEVE change assessment and transition

**Status:** Transition later reported completed.

### Architecture

![P11 architecture](../projects/11-prisma-geneve-transition/architecture.svg)

[Explanation](../projects/11-prisma-geneve-transition/architecture.md) · [Mermaid](../projects/11-prisma-geneve-transition/architecture.mmd) · [Graphviz](../projects/11-prisma-geneve-transition/architecture.dot)

## P12 — F5OS upgrade, authentication and optic recovery

**Status:** Rollback, retry and link recovery completed.

### Architecture

![P12 architecture](../projects/12-f5os-upgrade-recovery/architecture.svg)

[Explanation](../projects/12-f5os-upgrade-recovery/architecture.md) · [Mermaid](../projects/12-f5os-upgrade-recovery/architecture.mmd) · [Graphviz](../projects/12-f5os-upgrade-recovery/architecture.dot)

## P13 — Temporary intercompany VPN and route propagation

**Status:** Connectivity delivered; later phases bounded.

### Architecture

![P13 architecture](../projects/13-intercompany-vpn-integration/architecture.svg)

[Explanation](../projects/13-intercompany-vpn-integration/architecture.md) · [Mermaid](../projects/13-intercompany-vpn-integration/architecture.mmd) · [Graphviz](../projects/13-intercompany-vpn-integration/architecture.dot)

## P14 — Panorama cleanup and ordered Expedition merge scripting

**Status:** Completed cleanup; recurring governance continues.

### Architecture

![P14 architecture](../projects/14-panorama-cleanup-scripting/architecture.svg)

[Explanation](../projects/14-panorama-cleanup-scripting/architecture.md) · [Mermaid](../projects/14-panorama-cleanup-scripting/architecture.mmd) · [Graphviz](../projects/14-panorama-cleanup-scripting/architecture.dot)

### Reference Reconciliation

![P14 reference-reconciliation](../projects/14-panorama-cleanup-scripting/reference-reconciliation.svg)

[Explanation](../projects/14-panorama-cleanup-scripting/reference-reconciliation.md) · [Mermaid](../projects/14-panorama-cleanup-scripting/reference-reconciliation.mmd) · [Graphviz](../projects/14-panorama-cleanup-scripting/reference-reconciliation.dot)

## P15 — VPN identity-tenant migration and fallback

**Status:** Specific fixes completed; target migration deferred.

### Architecture

![P15 architecture](../projects/15-vpn-identity-tenant-migration/architecture.svg)

[Explanation](../projects/15-vpn-identity-tenant-migration/architecture.md) · [Mermaid](../projects/15-vpn-identity-tenant-migration/architecture.mmd) · [Graphviz](../projects/15-vpn-identity-tenant-migration/architecture.dot)

### Authentication Checkpoints

![P15 authentication-checkpoints](../projects/15-vpn-identity-tenant-migration/authentication-checkpoints.svg)

[Explanation](../projects/15-vpn-identity-tenant-migration/authentication-checkpoints.md) · [Mermaid](../projects/15-vpn-identity-tenant-migration/authentication-checkpoints.mmd) · [Graphviz](../projects/15-vpn-identity-tenant-migration/authentication-checkpoints.dot)

## P16 — Regional Barracuda-to-FortiGate migration

**Status:** Performed migration and hardening; acceptance limits.

### Architecture

![P16 architecture](../projects/16-barracuda-fortigate-migration/architecture.svg)

[Explanation](../projects/16-barracuda-fortigate-migration/architecture.md) · [Mermaid](../projects/16-barracuda-fortigate-migration/architecture.mmd) · [Graphviz](../projects/16-barracuda-fortigate-migration/architecture.dot)

### Migration Dependencies

![P16 migration-dependencies](../projects/16-barracuda-fortigate-migration/migration-dependencies.svg)

[Explanation](../projects/16-barracuda-fortigate-migration/migration-dependencies.md) · [Mermaid](../projects/16-barracuda-fortigate-migration/migration-dependencies.mmd) · [Graphviz](../projects/16-barracuda-fortigate-migration/migration-dependencies.dot)

## P17 — Application networking lab and field-service training

**Status:** Lab built; training delivered.

### Architecture

![P17 architecture](../projects/17-application-training-lab/architecture.svg)

[Explanation](../projects/17-application-training-lab/architecture.md) · [Mermaid](../projects/17-application-training-lab/architecture.mmd) · [Graphviz](../projects/17-application-training-lab/architecture.dot)

### Lab Service Roles

![P17 lab-service-roles](../projects/17-application-training-lab/lab-service-roles.svg)

[Explanation](../projects/17-application-training-lab/lab-service-roles.md) · [Mermaid](../projects/17-application-training-lab/lab-service-roles.mmd) · [Graphviz](../projects/17-application-training-lab/lab-service-roles.dot)

## P18 — Two-site SonicWall-to-FortiGate migration

**Status:** Completed personal migration.

### Architecture

![P18 architecture](../projects/18-sonicwall-fortigate-migration/architecture.svg)

[Explanation](../projects/18-sonicwall-fortigate-migration/architecture.md) · [Mermaid](../projects/18-sonicwall-fortigate-migration/architecture.mmd) · [Graphviz](../projects/18-sonicwall-fortigate-migration/architecture.dot)

## P19 — Six-site network hardware refresh delivery

**Status:** Personal delivery confirmed across six sites.

### Architecture

![P19 architecture](../projects/19-six-site-hardware-refresh/architecture.svg)

[Explanation](../projects/19-six-site-hardware-refresh/architecture.md) · [Mermaid](../projects/19-six-site-hardware-refresh/architecture.mmd) · [Graphviz](../projects/19-six-site-hardware-refresh/architecture.dot)

## P20 — Regional container-platform network rollout

**Status:** Network design delivered; five-region rollout reported.

### Architecture

![P20 architecture](../projects/20-container-platform-network-rollout/architecture.svg)

[Explanation](../projects/20-container-platform-network-rollout/architecture.md) · [Mermaid](../projects/20-container-platform-network-rollout/architecture.mmd) · [Graphviz](../projects/20-container-platform-network-rollout/architecture.dot)

## P21 — Storage, database and management network segmentation

**Status:** Architecture and network deployment confirmed.

### Architecture

![P21 architecture](../projects/21-storage-application-network/architecture.svg)

[Explanation](../projects/21-storage-application-network/architecture.md) · [Mermaid](../projects/21-storage-application-network/architecture.mmd) · [Graphviz](../projects/21-storage-application-network/architecture.dot)

## P22 — Application and API networking across QA, UAT and production

**Status:** Go-live and environment testing confirmed; later additions open.

### Architecture

![P22 architecture](../projects/22-application-api-network/architecture.svg)

[Explanation](../projects/22-application-api-network/architecture.md) · [Mermaid](../projects/22-application-api-network/architecture.mmd) · [Graphviz](../projects/22-application-api-network/architecture.dot)

### Listener And Backend

![P22 listener-and-backend](../projects/22-application-api-network/listener-and-backend.svg)

[Explanation](../projects/22-application-api-network/listener-and-backend.md) · [Mermaid](../projects/22-application-api-network/listener-and-backend.mmd) · [Graphviz](../projects/22-application-api-network/listener-and-backend.dot)

## P23 — FortiGate-managed FortiSwitch lab builds

**Status:** Two lab contexts completed.

### Architecture

![P23 architecture](../projects/23-fortiswitch-lab-builds/architecture.svg)

[Explanation](../projects/23-fortiswitch-lab-builds/architecture.md) · [Mermaid](../projects/23-fortiswitch-lab-builds/architecture.mmd) · [Graphviz](../projects/23-fortiswitch-lab-builds/architecture.dot)

## P24 — Panorama capacity, cloud-log recovery and forwarding diagnostics

**Status:** Expansion/recovery completed; TCP loss investigation open.

### Architecture

![P24 architecture](../projects/24-panorama-logging-recovery/architecture.svg)

[Explanation](../projects/24-panorama-logging-recovery/architecture.md) · [Mermaid](../projects/24-panorama-logging-recovery/architecture.mmd) · [Graphviz](../projects/24-panorama-logging-recovery/architecture.dot)

### Recovery Versus Forwarding

![P24 recovery-versus-forwarding](../projects/24-panorama-logging-recovery/recovery-versus-forwarding.svg)

[Explanation](../projects/24-panorama-logging-recovery/recovery-versus-forwarding.md) · [Mermaid](../projects/24-panorama-logging-recovery/recovery-versus-forwarding.mmd) · [Graphviz](../projects/24-panorama-logging-recovery/recovery-versus-forwarding.dot)

## P25 — Prisma DLP/CASB and access-agent onboarding

**Status:** Participation / pilot planning; rollout unverified.

### Architecture

![P25 architecture](../projects/25-dlp-casb-onboarding/architecture.svg)

[Explanation](../projects/25-dlp-casb-onboarding/architecture.md) · [Mermaid](../projects/25-dlp-casb-onboarding/architecture.mmd) · [Graphviz](../projects/25-dlp-casb-onboarding/architecture.dot)

## P26 — Advanced Routing Engine migration assessment

**Status:** Assessment / plan; no production conversion proven.

### Architecture

![P26 architecture](../projects/26-advanced-routing-engine-assessment/architecture.svg)

[Explanation](../projects/26-advanced-routing-engine-assessment/architecture.md) · [Mermaid](../projects/26-advanced-routing-engine-assessment/architecture.mmd) · [Graphviz](../projects/26-advanced-routing-engine-assessment/architecture.dot)

## P27 — Palo Alto rule-creation curriculum and training

**Status:** Personally developed and delivered.

### Architecture

![P27 architecture](../projects/27-network-policy-training/architecture.svg)

[Explanation](../projects/27-network-policy-training/architecture.md) · [Mermaid](../projects/27-network-policy-training/architecture.mmd) · [Graphviz](../projects/27-network-policy-training/architecture.dot)

## P28 — Collaborative Panorama log-rate measurement

**Status:** Author-confirmed measurement work; final production collector artifact not recovered.

### Architecture

![P28 architecture](../projects/28-log-rate-measurement/architecture.svg)

[Explanation](../projects/28-log-rate-measurement/architecture.md) · [Mermaid](../projects/28-log-rate-measurement/architecture.mmd) · [Graphviz](../projects/28-log-rate-measurement/architecture.dot)

### Measurement Quality

![P28 measurement-quality](../projects/28-log-rate-measurement/measurement-quality.svg)

[Explanation](../projects/28-log-rate-measurement/measurement-quality.md) · [Mermaid](../projects/28-log-rate-measurement/measurement-quality.mmd) · [Graphviz](../projects/28-log-rate-measurement/measurement-quality.dot)

## P29 — Nexus-to-ESXi ARP/MAC path investigation

**Status:** Investigation documented; closure missing.

### Architecture

![P29 architecture](../projects/29-layer2-path-tracing/architecture.svg)

[Explanation](../projects/29-layer2-path-tracing/architecture.md) · [Mermaid](../projects/29-layer2-path-tracing/architecture.mmd) · [Graphviz](../projects/29-layer2-path-tracing/architecture.dot)

## P30 — Remote-access architecture with constrained addressing

**Status:** Requirements / investigation; acceptance missing.

### Architecture

![P30 architecture](../projects/30-remote-access-architecture/architecture.svg)

[Explanation](../projects/30-remote-access-architecture/architecture.md) · [Mermaid](../projects/30-remote-access-architecture/architecture.mmd) · [Graphviz](../projects/30-remote-access-architecture/architecture.dot)

## P31 — Five-site emergency FortiOS maintenance

**Status:** Completion reported; final version evidence incomplete.

### Architecture

![P31 architecture](../projects/31-emergency-fortios-maintenance/architecture.svg)

[Explanation](../projects/31-emergency-fortios-maintenance/architecture.md) · [Mermaid](../projects/31-emergency-fortios-maintenance/architecture.mmd) · [Graphviz](../projects/31-emergency-fortios-maintenance/architecture.dot)

## P32 — Two-site strategic spare inventory and order planning

**Status:** Data-center inventories complete; separate order open.

### Architecture

![P32 architecture](../projects/32-strategic-spares/architecture.svg)

[Explanation](../projects/32-strategic-spares/architecture.md) · [Mermaid](../projects/32-strategic-spares/architecture.mmd) · [Graphviz](../projects/32-strategic-spares/architecture.dot)

## P33 — Hybrid-cloud and application-network integrations

**Status:** Recurring workstream; record-specific outcomes.

### Architecture

![P33 architecture](../projects/33-hybrid-cloud-integrations/architecture.svg)

[Explanation](../projects/33-hybrid-cloud-integrations/architecture.md) · [Mermaid](../projects/33-hybrid-cloud-integrations/architecture.mmd) · [Graphviz](../projects/33-hybrid-cloud-integrations/architecture.dot)

## P34 — Cross-platform connectivity troubleshooting

**Status:** Mixed resolved, partial and open cases.

### Architecture

![P34 architecture](../projects/34-connectivity-troubleshooting/architecture.svg)

[Explanation](../projects/34-connectivity-troubleshooting/architecture.md) · [Mermaid](../projects/34-connectivity-troubleshooting/architecture.mmd) · [Graphviz](../projects/34-connectivity-troubleshooting/architecture.dot)

### Regional Management Recovery

![P34 regional-management-recovery](../projects/34-connectivity-troubleshooting/regional-management-recovery.svg)

[Explanation](../projects/34-connectivity-troubleshooting/regional-management-recovery.md) · [Mermaid](../projects/34-connectivity-troubleshooting/regional-management-recovery.mmd) · [Graphviz](../projects/34-connectivity-troubleshooting/regional-management-recovery.dot)

## P35 — Monitoring and log-transport network integration

**Status:** Mixed implementation and requested work.

### Architecture

![P35 architecture](../projects/35-monitoring-log-transport/architecture.svg)

[Explanation](../projects/35-monitoring-log-transport/architecture.md) · [Mermaid](../projects/35-monitoring-log-transport/architecture.mmd) · [Graphviz](../projects/35-monitoring-log-transport/architecture.dot)

## P36 — Identity, certificate and administrative-access dependencies

**Status:** Recurring workstream; scoped outcomes.

### Architecture

![P36 architecture](../projects/36-identity-certificates-dns/architecture.svg)

[Explanation](../projects/36-identity-certificates-dns/architecture.md) · [Mermaid](../projects/36-identity-certificates-dns/architecture.mmd) · [Graphviz](../projects/36-identity-certificates-dns/architecture.dot)

## P37 — Security-control and authorized assessment enablement

**Status:** Mixed implemented controls and request scope.

### Architecture

![P37 architecture](../projects/37-security-control-integration/architecture.svg)

[Explanation](../projects/37-security-control-integration/architecture.md) · [Mermaid](../projects/37-security-control-integration/architecture.mmd) · [Graphviz](../projects/37-security-control-integration/architecture.dot)

## P38 — Five-site FortiManager migration plan

**Status:** Created and personally assigned; completion unverified.

### Architecture

![P38 architecture](../projects/38-fortimanager-migration-plan/architecture.svg)

[Explanation](../projects/38-fortimanager-migration-plan/architecture.md) · [Mermaid](../projects/38-fortimanager-migration-plan/architecture.mmd) · [Graphviz](../projects/38-fortimanager-migration-plan/architecture.dot)

## P39 — Network software and content lifecycle

**Status:** Recurring maintenance; record-specific completion.

### Architecture

![P39 architecture](../projects/39-network-software-lifecycle/architecture.svg)

[Explanation](../projects/39-network-software-lifecycle/architecture.md) · [Mermaid](../projects/39-network-software-lifecycle/architecture.mmd) · [Graphviz](../projects/39-network-software-lifecycle/architecture.dot)

## P40 — Dependency-aware decommissioning and restoration

**Status:** Recurring operations; reversals preserved.

### Architecture

![P40 architecture](../projects/40-decommissioning-restoration/architecture.svg)

[Explanation](../projects/40-decommissioning-restoration/architecture.md) · [Mermaid](../projects/40-decommissioning-restoration/architecture.mmd) · [Graphviz](../projects/40-decommissioning-restoration/architecture.dot)

## P41 — Hosted-firewall physical and cross-Panorama migration

**Status:** Migration supported; overlapping cleanup work.

### Architecture

![P41 architecture](../projects/41-hosted-firewall-manager-migration/architecture.svg)

[Explanation](../projects/41-hosted-firewall-manager-migration/architecture.md) · [Mermaid](../projects/41-hosted-firewall-manager-migration/architecture.mmd) · [Graphviz](../projects/41-hosted-firewall-manager-migration/architecture.dot)

### Ownership And Cutover

![P41 ownership-and-cutover](../projects/41-hosted-firewall-manager-migration/ownership-and-cutover.svg)

[Explanation](../projects/41-hosted-firewall-manager-migration/ownership-and-cutover.md) · [Mermaid](../projects/41-hosted-firewall-manager-migration/ownership-and-cutover.mmd) · [Graphviz](../projects/41-hosted-firewall-manager-migration/ownership-and-cutover.dot)

## P42 — Cisco Nexus NX-OS upgrade and ISSU qualification

**Status:** Started October 20, 2026; qualification and planning; no upgrade completion recorded.

### Architecture

![P42 architecture](../projects/42-nexus-issu-program/architecture.svg)

[Explanation](../projects/42-nexus-issu-program/architecture.md) · [Mermaid](../projects/42-nexus-issu-program/architecture.mmd) · [Graphviz](../projects/42-nexus-issu-program/architecture.dot)

