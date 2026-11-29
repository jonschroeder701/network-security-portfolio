# P39 — Network software and content lifecycle

**Status as of October 18, 2026:** Recurring maintenance; record-specific completion.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Coordinate software/content maintenance for vulnerability, reliability, compatibility and authentication needs.

## My contribution

Created or received lifecycle changes, designed HA/site sequencing, coordinated validation and managed update dependencies.

## Supported outcome

Nineteen tagged records preserve requested releases and responsibility. Only later explicit outcomes establish completion; P31 and P12 contain stronger completion evidence for their specific work.

## Engineering details

- Requests include PAN-OS 11.1.9 to 11.1.14; 11.1.12 to 11.2.7-h4; 11.2.7-h4 to 11.2.10-h2; and distinct 11.2.10-h6/h7 to 11.2.12 contexts.
- FortiOS 7.2.11 to 7.4.12 and 7.4.12 to 7.4.13 are requested paths, not recommended current releases.
- F5 platform 1.7.0-8741 to 1.8.4 is not a TMOS version claim.
- Apps and Threats / WildFire schedule changes aimed at HA content consistency; their presence does not certify complete fleet synchronization.
- A planned one-to-two-second failover interruption is an estimate, not a measured result.

## Remaining evidence

Need actual start/end, final per-device inventory, HA/application validation and canceled/replacement request relationships.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 19 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
