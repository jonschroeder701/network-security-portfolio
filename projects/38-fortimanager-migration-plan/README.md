# P38 — Five-site FortiManager migration plan

**Status as of October 18, 2026:** Created and personally assigned; completion unverified.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Move five regional firewall environments to a new manager while preserving configuration ownership and synchronization.

## My contribution

Created the change and received the implementation task, with a detailed sequence for backup, compatibility, registration, import and validation.

## Supported outcome

Planning and assigned responsibility are supported by SC0193. Assignment alone does not establish that all five migrations executed or completed.

## Engineering details

- Review old/new central-management ownership and FortiOS/FortiManager compatibility before changing registration.
- Import policy, map packages and provisioning templates, then inspect installation scope.
- FortiOS 7.2 appears as major-version context only; exact source/target manager builds are unknown.
- This is separate from Barracuda platform replacement and Panorama migration; do not combine their outcomes.

## Remaining evidence

Need actual execution dates, old/new versions, per-site synchronization and connectivity acceptance.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 1 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
