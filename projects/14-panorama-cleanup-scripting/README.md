# P14 — Panorama cleanup and ordered Expedition merge scripting

**Status as of October 18, 2026:** Completed cleanup; recurring governance continues.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Remove duplicate configuration and improve rule quality without breaking dependency order or losing device-group scope.

## My contribution

Personally authored ordered CLI merge scripts for two environments; reviewed and hardened rules, disabled unused rules, standardized profiles/tags and reconciled local/Shared references.

## Supported outcome

Cleanup completion is directly confirmed. Approximately 2,000 rules were reviewed in **this scripted cleanup subset** of the broader approximately 10,000-rule [firewall policy review program](../47-firewall-policy-cleanup/README.md); about half were edited and about 200 unused rules disabled. The 2,000 must not be added to the 10,000, and the latter is not a total deletion count. Weekly four-hour sessions describe cadence; total hours are unknown.

## Engineering details

- Three distinct command documents contain 1,008 listed commands: 476 main, 56 VPN-focused and 476 for the second environment. Resubmissions are counted once.
- The second script spans 14 categories, 33 device groups plus Shared, 374 merge and 102 replace entries. These are listed commands, not executions or deleted objects.
- Definitions precede groups and rulebases. Objects must be reconciled across security, NAT, PBF and decryption references.
- Later service-change records describe 100-day no-hit disable and another 100-day deletion-review windows. Earlier 90-day review discussion is separate, not a universal policy.
- Hit-counter resets affect the observation baseline. Owner/context review remains necessary before retiring a rule.
- New offline planning examples in this repository are explicitly reconstructed, not the unavailable original scripts.

## Remaining evidence

Sanitized original command transcriptions are now included; dated execution/validation output remains useful. No measured labor savings or security-effectiveness percentage is available.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 54 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)

[Additional engineering view](reference-reconciliation.md)

## Recovered original script evidence

[Three sanitized command transcriptions](original-scripts/README.md) preserve 1,008 listed commands: 56 in the VPN scope and 476 in each broader manager document. These counts are command-list scope, not object deletions or executed-change counts.

## Engineering deep dive

[Detailed architecture and LLD decisions](engineering-design.md) · [Implementation and acceptance runbook](engineering-runbook.md) · [Read-only CLI reference](operational-checks.cli.txt)

[Offline rule-review demonstration](offline-rule-audit.md) with synthetic fixtures and unit tests.

## Independent engineering exercise

[Independent policy-order and negative-test exercise](policy-migration-lab.md).
