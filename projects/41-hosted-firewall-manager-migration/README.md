# P41 — Hosted-firewall physical and cross-Panorama migration

**Status as of October 18, 2026:** Migration supported; overlapping cleanup work.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Move hosted firewalls and their configuration into the target infrastructure/management hierarchy without losing local or central dependencies.

## My contribution

Disconnected old management ownership, preserved effective configuration locally, imported into the target manager, reconciled local/template boundaries and coordinated physical port/TAP cleanup.

## Supported outcome

The earlier detailed account supports cross-manager migration and reconciliation. P41 is a new index label for existing work, not a second identical migration added to P14 totals.

## Engineering details

- A January 2025 phase-one request anchors the cross-manager move; phase two addressed duplicates after two firewalls entered the destination manager.
- Thousands of duplicate objects describes the reported problem, not a verified deletion count.
- Later changes standardized profiles, moved rules/device groups and removed redundant local configuration.
- Physical port migration, TAP cleanup and resetting unused switch ports are separate from manager configuration changes.
- The approximately 2,000-rule cleanup total belongs to overlapping broader work and must not be multiplied by phases or change windows.

## Remaining evidence

Need dated physical/manager final-state comparison and acceptance for individual subphases. Avoid double-counting with P14 and P02.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 26 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)

[Additional engineering view](ownership-and-cutover.md)
