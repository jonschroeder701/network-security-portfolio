# Network engineering and security portfolio

Hands-on network security, firewall migration, application delivery, routing, operational recovery and technical training. These case studies explain the problem, personal contribution, engineering decisions, validation and supported outcome.

**Evidence reviewed through October 21, 2026, with the service-change snapshot retained at October 18.** The portfolio contains 42 project/workstream groups and 439 linked change-evidence records. Some groups overlap; some are designs or ongoing operations. Neither count is a count of completed independent implementations.

## Start with these cases

| Case | What it demonstrates | Supported outcome |
|---|---|---|
| [Firewall hardware refresh](projects/01-firewall-hardware-refresh/README.md) | Two-site HA cutovers, configuration ownership, ARP and physical dependencies | Both cutovers and later failover confirmed |
| [Panorama reconciliation](projects/02-panorama-configuration-reconciliation/README.md) | Local/central drift, reference analysis, ordered migration | Completed; zero downtime reported |
| [Cleanup and merge scripting](projects/14-panorama-cleanup-scripting/README.md) | Personally authored CLI workflow and traffic-guided policy hardening | Completed cleanup; approximately 2,000 rules reviewed |
| [Application/API networking](projects/22-application-api-network/README.md) | QA/UAT/production delivery, WAF, LTM and multi-layer acceptance | Go-live confirmed; later additions tracked separately |
| [Logging recovery](projects/24-panorama-logging-recovery/README.md) | Capacity, failed-change recovery, cloud ingestion and end-to-end diagnostics | Expansion/cloud recovery complete; TCP loss investigation open |
| [OOBM architecture](projects/04-oobm-network-redesign/README.md) | Multi-vendor HA/vPC design, procurement and rollback requirements | Design/procurement, not a completed cutover |
| [Regional firewall migration](projects/16-barracuda-fortigate-migration/README.md) | Legacy policy hardening, site variables, routing and staged cutover | Personal migration/hardening supported |
| [Technical training](projects/27-network-policy-training/README.md) | Authored curriculum, scoped rule creation and operational knowledge transfer | Class developed and delivered |

## Browse the full portfolio

- [All 42 projects and workstreams](projects/README.md)
- [Reading guide by engineering interest](docs/REVIEW_GUIDE.md)
- [Skills and contribution index](docs/SKILLS_INDEX.md)
- [Change evidence and searchable JSON](evidence/README.md)
- [Specific missing documentation](docs/DOCUMENTATION_GAPS.md)
- [Supporting incidents and training](docs/OPERATIONS_AND_TRAINING.md)
- [Synthetic examples and validation](examples/README.md)

Each project contains a `README.md`, a Mermaid architecture diagram and its `.mmd` source, a reconstructed runbook/acceptance worksheet, an evidence index and selected detailed evidence notes. The project README states the current conclusion; dated historical checkpoints remain in the notes.

## Evidence and privacy

The source material is a reconciled career inventory and a ServiceNow-notification evidence ledger. It is not a complete export of all chats or a live ServiceNow database. Assigned work, proposed changes, observed configuration and confirmed outcomes remain distinct. Read the [evidence rules](docs/EVIDENCE.md) before interpreting counts.

Private names, sites, hostnames, addresses, identifiers, secrets, commercial information and original exports are excluded. Where examples need network values, they use consistent fictional host roles and an explicit [address register](docs/ADDRESSING.md). See the [sanitization approach](docs/SANITIZATION.md).

Diagrams and demonstration examples are newly reconstructed portfolio material, with historical source work credited under the [ownership clarification](docs/OWNERSHIP.md). P14 separately includes sanitized transcriptions of the author’s original CLI command lists. Reconstructed material is not a production configuration, guaranteed complete topology or proof of a newly executed lab.

## Try the offline examples

Requires Python 3.10 or later. No third-party Python packages or network credentials are needed.

```bash
python tools/validate_repo.py
python -m unittest discover -s tests -v
python tools/analyze_samples.py examples/log-rate/samples.json
python tools/validate_merge_plan.py examples/merge-plan/plan.json
python tools/calculate_stock.py examples/spares/inventory.json
```

Optional PAC checks require Node.js: `node tools/test_pac.js`. The offline egress parser is PowerShell source; see its example README and the [validation report](docs/VALIDATION.md) for execution limits.

## Using this repository

Read [START_HERE.md](START_HERE.md) for a practical upload checklist. [PUBLISHING.md](docs/PUBLISHING.md) covers repository setup, licensing and future updates. No GitHub repository has been created or published by this documentation build. No license is selected on the author's behalf.

## October 21 documentation expansion

- [Ownership clarification](docs/OWNERSHIP.md) applies to supplied work and source artifacts.
- [Diagram atlas](docs/DIAGRAM_ATLAS.md) includes a rendered SVG and editable source for every project.
- [Documentation coverage](docs/DOCUMENTATION_COVERAGE.md) maps every project to its documents and diagrams.
- [Nexus ISSU program](projects/42-nexus-issu-program/README.md) is newly included as a planning project.

## Hardware, software and date audit

The [source register](docs/VERSION_DATE_REGISTER.md) adds 30 precise observations and indexes 566 uploaded source entries. [Machine-readable evidence](evidence/version-date-register.json) retains source IDs, date meanings and review limits. All 513 non-video entries were accounted for, including 92 exact duplicates; 53 recording entries were indexed but not replayed.
