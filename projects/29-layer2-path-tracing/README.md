# P29 — Nexus-to-ESXi ARP/MAC path investigation

**Status as of October 18, 2026:** Investigation documented; closure missing.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Trace endpoint reachability through multiple switching layers without prematurely assigning a VLAN, aggregation or host cause.

## My contribution

Correlated two endpoint ARP/MAC entries, followed port-channel and trunk paths through Nexus switching and identified ESXi uplink context.

## Supported outcome

The September 16, 2025 notes establish systematic evidence collection. Final cause, corrective change and successful closure are not recorded.

## Engineering details

- The investigated VLAN appears on both captured trunk lists even though complete allowed lists differ; a missing-VLAN root cause is not established.
- Upstream links show LACP/vPC context; captured host-facing aggregation shows protocol NONE, so it is static in that snapshot.
- Port-channel numbers are local to devices. The public diagram uses functional labels instead of original ports/MACs.
- Core NX-OS 10.3(6) and downstream 9.3(10) are source-specific observations; no fleet version claim follows.

## Remaining evidence

Need endpoint capture/counters, host teaming state and incident conclusion. This is separate from the later resolved OSPF MTU incident.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 0 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
