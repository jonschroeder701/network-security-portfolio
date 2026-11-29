# P26 — Advanced Routing Engine migration assessment

**Status as of October 18, 2026:** Assessment / plan; no production conversion proven.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Evaluate routing-engine change risk across two Panorama estates and two data centers with BGP, OSPF and static dependencies.

## My contribution

Received the assessment responsibility, gathered constraints and requested a phased migration plan using inter-site traffic shifts.

## Supported outcome

Architecture evaluation and phased planning are supported. No completed production conversion or measured routing benefit is established.

## Engineering details

- Move the less critical location first where traffic can be shifted, then validate before the next estate/site.
- Zero downtime is a requirement, not an achieved result.
- Route policy, redistribution, next-hop behavior, connected/static dependencies and recovery must be inventoried before proposing a cutover.
- A previous lab with two virtual firewalls is learning/preparation context, not production migration evidence.

## Remaining evidence

Need chosen software/device compatibility, route-policy equivalence, lab results, approved rollback and actual cutover evidence.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 0 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
