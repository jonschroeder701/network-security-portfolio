# P31 — Five-site emergency FortiOS maintenance

**Status as of October 18, 2026:** Completion reported; final version evidence incomplete.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Deliver urgent regional firewall maintenance while coordinating change control and service validation.

## My contribution

Personally completed the later five-site emergency upgrades. An earlier maintenance episode had colleague execution with personal change/validation support and is kept separate.

## Supported outcome

The latest update reports five sites completed. FortiOS 7.4.12 to 7.4.13 is the discussed path; per-device final version/HA output is not attached.

## Engineering details

- Do not infer an exact CVE, measured outage or numerical risk reduction from the word emergency.
- A later completion statement supports performed work but does not retroactively close every related change request.
- The wider P39 lifecycle workstream includes overlapping maintenance evidence and is not an additional set of five sites.

## Remaining evidence

Need per-site final versions, HA health, representative application checks and any actual interruption measurement.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 0 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
