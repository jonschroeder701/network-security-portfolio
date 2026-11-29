# P06 — Browser-mediated contractor RDP

**Status as of October 18, 2026:** Implemented and tested.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Provide selected contractors with browser-mediated desktop access to approved internal destinations.

## My contribution

Configured remote connections/entitlements, Explicit Proxy and Mobile User policy, on-premises firewall access and routing; coordinated cloud-specific target paths.

## Supported outcome

Implementation and successful testing are directly confirmed. Later scope describes approximately 50 users, 40 destinations and four contractor groups; earlier 25, 46 and more-than-50 target snapshots describe evolving scopes and are not additive.

## Engineering details

- Model a connection as an entitlement plus a reachable destination, not a published shortcut alone.
- The path spans SCM controls, proxy/mobile-user policy, service connections, downstream firewalls and the target service.
- An AWS jump-server path was tested successfully with cloud-owner routing collaboration.
- Manual connection catalogs and a jump-host workaround addressed a historical scale constraint; no current product limit is asserted.
- Audio and endpoint workarounds in other incidents are not proof of a product-wide RDP audio fix.

## Remaining evidence

The final deduplicated user/target matrix and session-control acceptance outputs are not supplied. Earlier and later scope counts cannot be forced into one exact population.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 8 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
