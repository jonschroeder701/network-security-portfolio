# P19 — Six-site network hardware refresh delivery

**Status as of October 18, 2026:** Personal delivery confirmed across six sites.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Modernize distributed application infrastructure under site-specific topology, timing, power and remote-hands constraints.

## My contribution

Installed equipment in racks, configured network hardware, shipped prepared equipment and participated in cutover for six sites.

## Supported outcome

Personal six-site delivery is directly confirmed. One captured cutover ended with the downstream network reconnected, no SolarWinds nodes down and a healthy application-floor observation; this is not an all-site zero-downtime metric.

## Engineering details

- Cisco C9300 stack references include VLAN/SVI, AAA, relay, trunking, routing and static aggregation details.
- One reference has 17 SVIs, 16 addressed, and 36 helper statements; these are configuration counts, not independently deployed subnet totals.
- Three CDP workbooks contain 362 link observations with overlapping neighbors, not 362 devices or cable moves.
- Layer 2, Layer 3 and hybrid site patterns required separate cutover planning.
- Rack/shipping participation is personal; inherited configuration authorship, topology parser authorship and team-specific commands remain separately attributed.

## Remaining evidence

Need dated per-site acceptance and complete final model/software inventory for an exact six-site implementation register.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 0 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
