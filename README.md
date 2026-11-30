# Network Security Engineering Portfolio

Senior Network Engineer specializing in enterprise firewall platforms, security policy, secure application delivery, routing, data-center availability, and cloud networking. This portfolio contains **sanitized professional case studies**, firsthand **Azure lab work**, supporting design examples, and evidence-aware validation notes.

## Featured projects

| Project | Technical focus |
| --- | --- |
| [01 · Azure Network Security & Hybrid Networking Lab](projects/01-AZURE_LAB/README.md) | Hands-on hub-and-spoke, UDR/NVA, NSGs, private storage, managed identity, VPN/BGP, and four curated validation screenshots |
| [02 · Panorama configuration reconciliation](projects/02-panorama-configuration-reconciliation/README.md) | Local-to-Panorama object/template migration and zero-downtime validation |
| [03 · Palo Alto PA-3440 hardware refresh](projects/03-firewall-hardware-refresh/README.md) | Eight replacement appliances, HA and cutovers across two data centers with zero downtime |
| [14 · Firewall rule cleanup scripting](projects/14-panorama-cleanup-scripting/README.md) | Approximately 2,000-rule scripted subset within a broader approximately 10,000-rule review |
| [20 · Container platform network rollout](projects/20-container-platform-network-rollout/README.md) | VLANs, SVIs, ingress testing, segmentation and network handoff |
| [22 · Application/API network engineering](projects/22-application-api-network/README.md) | DNS, F5 LTM/Advanced WAF, application paths and test boundaries |
| [44 · Agentic AP and BeOnPay](projects/44-application-delivery/README.md) | Two distinct successful IGT application delivery/validation initiatives |
| [48 · Separate Palo Alto data-center refresh](projects/48-palo-alto-datacenter-refresh/README.md) | Independent PA-3200 to PA-5400-family refresh with zero downtime |

**[Browse all 50 numbered project folders](projects/README.md)**. Numbered folders are presented in display order; original **P01–P42 source workstream IDs** remain unchanged for the historical evidence ledger and do not always equal the folder number.

## Explore the portfolio

- [Technical reading guide](docs/REVIEW_GUIDE.md) and [skills-to-project index](docs/SKILLS_INDEX.md)
- [Architecture atlas](docs/DIAGRAM_ATLAS.md) and [repository navigation guide](docs/REPOSITORY_STRUCTURE.md)
- [Engineering evidence and change records](evidence/README.md)
- [Shared synthetic examples, documentation templates and reference diagrams](resources/README.md)
- [Offline validation tools](tools/README.md) and [automated tests](tests/README.md)
- [Source attribution and publication safeguards](docs/OWNERSHIP.md) · [Security status](docs/SECURITY_REVIEW.md)
- [Preserved previous versions](Archived@/README.md)

## Scope, ethics, and reliability

Professional case studies are reconstructed from engineering records and separate author-confirmed outcome clarifications; they distinguish completed work from planning, participation, and unresolved follow-up. Sample code and diagrams are synthetic explanations, **not production exports**. The personal Azure lab uses a Linux forwarding VM—not a Palo Alto VM-Series implementation. Selected Azure screenshots have been sanitized; the unredacted originals are held only in an encrypted archive under `Archived@` with a separately retained private key.

The historical source workstream inventory contains **42 identifiers** and **439** selected change records; these are not claims of 42 deployments or 439 individually completed implementations. The portfolio contains **50 numbered directories**, including a personal lab, related narratives, and separate projects. The relationship between folder numbers and historical source IDs is documented in the [project catalog](projects/README.md).

The public `Archived@` directory is not a private GitHub folder. Previously sensitive Azure evidence may persist in older GitHub pull-request references pending GitHub Support review; see the [support handoff](docs/GITHUB_SUPPORT_PURGE.md).

## Contributing and maintenance

[Contributor guidelines](CONTRIBUTING.md) · [Publishing procedure](docs/PUBLISHING.md) · [Repository structure and path conventions](docs/REPOSITORY_STRUCTURE.md)

## Detailed technical case studies

[Flagship engineering design and validation collection](docs/FLAGSHIP_ENGINEERING.md) — reconstructed architecture diagrams, LLD decisions, implementation gates and a reproducible offline policy-review example.

Explore the [independent engineering exercises](docs/FLAGSHIP_ENGINEERING.md) for synthetic gateway migration, policy narrowing, identity acceptance, application delivery, logging counter analysis and redundant switch readiness. The executable demonstrations use local fictional fixtures only.
