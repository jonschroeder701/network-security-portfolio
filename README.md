# Jonathon Schroeder | Network Security Engineering Portfolio

Senior Network Engineer focused on enterprise firewalls, secure application delivery, routing, hybrid networking, operational recovery, and practical technical documentation. My experience includes Palo Alto Networks NGFW/Panorama, Prisma Access, FortiGate/FortiManager, F5, and network services across distributed environments.

This portfolio contains **selected professional case studies**, **a personal Azure lab**, and **sanitized demonstration material**. It is organized for technical review rather than as a count of completed projects. Some numbered entries are ongoing workstreams, design exercises, or investigations—not separately completed deployments.

## Start with these projects

| Case study | What it demonstrates | Evidence boundary |
| --- | --- | --- |
| [Azure network security and hybrid networking lab](projects/AZURE_LAB/README.md) | Hands-on hub-and-spoke routing, Linux NVA, NSGs, Private Endpoint, managed identity, VPN/BGP, load balancing, fault isolation, and a bounded Bicep exercise | Personal Azure lab; temporary modules and design-only topics are explicitly distinguished |
| [Panorama configuration reconciliation (P02)](projects/02-panorama-configuration-reconciliation/README.md) | Local-to-central configuration migration, reference integrity, templates, validation and HA considerations | Completed migration with zero downtime reported in the source record |
| [Policy cleanup and ordered scripting (P14)](projects/14-panorama-cleanup-scripting/README.md) | Traffic-informed rule review, object dependencies, Expedition, ordered CLI scripting and policy governance | Approximately 2,000-rule scripted subset within an approximately 10,000-rule review program |
| [Application delivery: Agentic AP and BeOnPay](projects/application-delivery/README.md) | Two distinct successful IGT projects: production app integration and separate validation | Separate outcomes; technical detail is stronger for Agentic AP than for BeOnPay |
| [Application and API networking (P22)](projects/22-application-api-network/README.md) | DNS, Palo Alto, F5 WAF/LTM, backend dependencies, QA/UAT/production and problem isolation | Go-live documented; later additions remain separately bounded |
| [Container-platform network rollout (P20)](projects/20-container-platform-network-rollout/README.md) | VLAN/SVI roles, routed dependencies, ingress, policy and regional handoffs | Network work documented; not a claim of installing the platform itself |
| [Out-of-band management redesign (P04)](projects/04-oobm-network-redesign/README.md) | Two-site architecture, HA/vPC dependencies, procurement, rollback planning | Design/procurement status; no completed cutover claimed |
| [Training lab and technical enablement (P17)](projects/17-application-training-lab/README.md) | Alternate edge-platform lab, deployment workflow and technician training | Built lab and delivered training; bounded acceptance evidence |

## Browse by interest

- **Firewalls, Panorama and policy:** [P01 firewall refresh](projects/01-firewall-hardware-refresh/README.md), [P02 Panorama reconciliation](projects/02-panorama-configuration-reconciliation/README.md), [P14 cleanup scripting](projects/14-panorama-cleanup-scripting/README.md), [P24 logging recovery](projects/24-panorama-logging-recovery/README.md)
- **Access and identity:** [Prisma Browser/proxy (P05)](projects/05-prisma-browser-explicit-proxy/README.md), [RADIUS transition (P09)](projects/09-radius-authentication-transition/README.md), [VPN tenant/fallback work (P15)](projects/15-vpn-identity-tenant-migration/README.md)
- **Hybrid routing and application delivery:** [Intercompany VPN (P13)](projects/13-intercompany-vpn-integration/README.md), [Container networking (P20)](projects/20-container-platform-network-rollout/README.md), [Application/API delivery (P22)](projects/22-application-api-network/README.md)
- **Hands-on cloud:** [Azure networking lab](projects/AZURE_LAB/README.md) with [day-by-day notes](projects/AZURE_LAB/DOCS/day-by-day.md), [architecture](projects/AZURE_LAB/DOCS/architecture.md) and [troubleshooting](projects/AZURE_LAB/DOCS/LAB%2013%20-%20troubleshooting.md)
- **Full directory:** [All numbered projects, additional cases and status notes](projects/README.md) · [Reading guide](docs/REVIEW_GUIDE.md) · [Skills index](docs/SKILLS_INDEX.md)

## How these materials should be interpreted

Professional case studies are reconstructed from the author's career inventory and supporting records; their outcome sections distinguish verified or reported completion from planning, assignment and unresolved follow-ups. Diagrams, synthetic configurations and runbooks are **portfolio illustrations**, not unqualified as-built production drawings or vendor-supported deployment recipes. For example, the Azure lab's Linux forwarding VM is **not** a Palo Alto VM-Series firewall, and the small Bicep practice deployment did **not** recreate its entire topology.

The structured professional-work snapshot primarily reflects records reconciled through **October 18–21, 2026**. Newer, independently documented lab material has its own evidence/status boundaries. This repository does not imply a live view of production infrastructure.

[Project attribution](docs/OWNERSHIP.md) · [Evidence interpretation](docs/EVIDENCE.md) · [Publication and privacy guidance](docs/SECURITY_REVIEW.md) · [Consolidation plan](docs/CONSOLIDATION_PLAN.md)

## Documentation and tooling

The repository also includes [synthetic examples](examples/README.md), [validation tools](tools/README.md), and [documentation templates](templates/README.md). These are supporting assets, not substitutes for project-specific engineering evidence.

**Navigation note:** Four overlapping cases were integrated into numbered projects; previously published originals remain in [Archived@](Archived@/README.md). Additional engineer-confirmed project relationships are documented in the [consolidation register](docs/CONSOLIDATION_PLAN.md). The public archive is not a private backup; see [private archive handoff](docs/PRIVATE_ARCHIVE_HANDOFF.md).

## Azure evidence publication and original-source preservation

[View four curated Azure validation screenshots](projects/AZURE_LAB/PUBLIC_EVIDENCE/README.md), alongside the [full written Azure lab](projects/AZURE_LAB/README.md). The original unredacted image/export collection is preserved in an [encrypted, authenticated Archived@ backup](Archived@/azure-originals-encrypted/README.md) that requires a separately held private key to restore. Documentation and sanitized architectural diagrams remain available to reviewers; original raw cloud identifiers were removed from the current public evidence tree. Historical GitHub references require a separate history audit.
