# P07 — F5 WAF request rejection and logging

**Status as of October 18, 2026:** Resolved application-format incident.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Find why an application request was rejected at the WAF before reaching its expected gateway.

## My contribution

Inspected virtual server/policy configuration, attached a request-logging profile, correlated support IDs and live reproductions, and worked with the application owner on request formatting.

## Supported outcome

A malformed request containing an unencoded space produced a Bad HTTP version violation. Application-side URL reformatting/encoding resolved the case. Logging attachment was personally performed; application code authorship is not claimed.

## Engineering details

- BIG-IP 17.1.3.2 is recorded in this incident context; P22 policy XML separately reports 17.1.3 metadata.
- A globally blocking policy did not guarantee sufficient request-log visibility; the inspected virtual server lacked an attached security logging profile.
- Support-ID correlation connected the user-visible rejection to an HTTP validation event.
- The later P22 export comparison distinguishes signature staging from enforcement and personal changes from observed state differences.

## Remaining evidence

No measured MTTR, transaction volume, attack-prevention rate or final long-term logging-retention result is established.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 0 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
