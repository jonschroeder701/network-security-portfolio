# Detailed engineering case-study collection

[Portfolio home](../README.md) · [Project catalog](../projects/README.md)

These supplements turn existing publicly described experience into engineering review artifacts, without claiming that fictional lab examples were deployed. Each project includes a logical diagram with editable Mermaid, design reasoning, a staged runbook and a read-only CLI reference. Actual production topology, internal records and credentials remain excluded.

| Project | Design | Implementation and acceptance |
| --- | --- | --- |
| Panorama policy and template reconciliation | [Architecture and LLD decisions](../projects/02-panorama-configuration-reconciliation/engineering-design.md) | [Runbook](../projects/02-panorama-configuration-reconciliation/engineering-runbook.md) |
| PA-3440 two-data-center refresh | [Architecture and LLD decisions](../projects/03-firewall-hardware-refresh/engineering-design.md) | [Runbook](../projects/03-firewall-hardware-refresh/engineering-runbook.md) |
| Two-site OOBM design and migration | [Architecture and LLD decisions](../projects/04-oobm-network-redesign/engineering-design.md) | [Runbook](../projects/04-oobm-network-redesign/engineering-runbook.md) |
| Dependency-aware policy cleanup | [Architecture and LLD decisions](../projects/14-panorama-cleanup-scripting/engineering-design.md) | [Runbook](../projects/14-panorama-cleanup-scripting/engineering-runbook.md) |
| GlobalProtect identity migration | [Architecture and LLD decisions](../projects/15-vpn-identity-tenant-migration/engineering-design.md) | [Runbook](../projects/15-vpn-identity-tenant-migration/engineering-runbook.md) |
| Container-platform network segmentation | [Architecture and LLD decisions](../projects/20-container-platform-network-rollout/engineering-design.md) | [Runbook](../projects/20-container-platform-network-rollout/engineering-runbook.md) |
| AI application delivery and separate validation engagement | [Architecture and LLD decisions](../projects/44-application-delivery/engineering-design.md) | [Runbook](../projects/44-application-delivery/engineering-runbook.md) |
| Enterprise firewall governance | [Architecture and LLD decisions](../projects/47-firewall-policy-cleanup/engineering-design.md) | [Runbook](../projects/47-firewall-policy-cleanup/engineering-runbook.md) |
| Independent PA-5400-family hardware refresh | [Architecture and LLD decisions](../projects/48-palo-alto-datacenter-refresh/engineering-design.md) | [Runbook](../projects/48-palo-alto-datacenter-refresh/engineering-runbook.md) |

## Reproducible offline demonstration

[Rule-review tool with synthetic input and expected results](../projects/14-panorama-cleanup-scripting/offline-rule-audit.md). This is newly authored demonstration code, not claimed production automation.

## Further depth requiring owner-approved source material

Actual per-port maps, approved production configurations, final validation captures, device-level upgrade evidence, and BeOnPay-specific architecture cannot be reconstructed faithfully without authorized source detail. Request approved sanitized derivatives only; retain unknowns rather than inventing values.

## Independent technical exercises

These examples were authored separately in the personal portfolio using fictional data and general engineering methods. They are not copies of work-account files, original production configurations, or claims of completed hardware tests.

| Exercise | Demonstrates |
| --- | --- |
| [Gateway ownership / return paths](../projects/04-oobm-network-redesign/gateway-lab.md) | Design rationale, expected acceptance and failure handling |
| [Policy narrowing](../projects/14-panorama-cleanup-scripting/policy-migration-lab.md) | Design rationale, expected acceptance and failure handling |
| [Identity and application acceptance](../projects/15-vpn-identity-tenant-migration/identity-validation-lab.md) | Design rationale, expected acceptance and failure handling |
| [Application delivery contracts](../projects/22-application-api-network/service-contract-lab.md) | Design rationale, expected acceptance and failure handling |
| [Logging counters and delivery analysis](../projects/24-panorama-logging-recovery/measurement-lab.md) | Executable interval analysis, reset checks, queue accounting |
| [Redundant switch maintenance](../projects/42-nexus-issu-program/qualification-lab.md) | Executable readiness gate and baseline comparison |

The logging and switch exercises include JSON fixtures, standalone Python tools and unit tests. CLI excerpts require compatible isolated lab platforms; they were not tested on live devices. The public historical status of the logging and switch projects remains bounded by previously published evidence; independent exercises do not establish additional production outcomes.
