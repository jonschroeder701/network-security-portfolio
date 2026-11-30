# P02 — Local configuration reconciliation into Panorama

**Status as of October 18, 2026:** Completed; zero downtime reported.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Recover central management of an HA pair whose local configuration had diverged while Panorama pushes failed.

## My contribution

Selected the active firewall as the configuration authority, renamed/reconciled local objects, imported configuration, moved rules, merged templates, used Expedition deduplication and validated commits and pushes.

## Supported outcome

Later direct confirmation establishes successful import, reconciliation, synchronization and push with zero downtime. Local rule changes were no longer required for the migrated scope.

## Engineering details

- The inventory includes 354 security, 28 NAT, 6 PBF and 7 Application Override rules: 395 rule entries of different types, not 395 security rules.
- Object inventory includes 1,199 addresses, 57 address groups, 150 services and 86 tags; counts are source scope, not independently re-audited deletion totals.
- Keep interfaces, zones, routes, tunnels, management and HA local where the project requires them. Service templates primarily carry shared DNS/NTP/authentication settings.
- Object names alone do not establish equality; compare values, references, scope and ownership.
- A missing GlobalProtect split-tunnel reference, disabled push settings and template-variable problems had to be corrected before clean validation.

## Remaining evidence

The underlying exports and original command files are not attached in this update. The public workflow is reconstructed and does not certify every original object independently.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 2 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)

## Engineering deep dive

[Detailed architecture and LLD decisions](engineering-design.md) · [Implementation and acceptance runbook](engineering-runbook.md) · [Read-only CLI reference](operational-checks.cli.txt)
