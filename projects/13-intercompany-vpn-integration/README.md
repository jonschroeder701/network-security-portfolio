# P13 — Temporary intercompany VPN and route propagation

**Status as of October 18, 2026:** Connectivity delivered; later phases bounded.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Provide temporary connectivity during organizational integration while routing domains and future physical interconnects differed.

## My contribution

Set up VPNs, routing and firewall access; prepared change requirements, documented path investigation and coordinated remote peers and experienced routing engineers.

## Supported outcome

Temporary tunnels and some connectivity worked. The route-distribution gap and phased delivery plan were identified; not all downstream postchecks or later interconnect phases are recorded.

## Engineering details

- The branch path involved OSPF to BGP to OSPF and, for relevant branches, a final BGP advertisement. That last transition was not universal.
- The traced path crossed Palo Alto VPN/firewall roles, FortiGate core, Nexus DCI and branch distribution.
- A peer workbook had inconsistent proposed phase-one integrity/DH settings and missing endpoints. These are unfinalized parameters, not a proven cause of the later routing gap.
- Separate completed change references can coexist with a canceled tracking request (SC0092); the tracker is not an additional implementation.

## Remaining evidence

Need agreed peer parameters, negotiated-state outputs, per-prefix downstream postchecks and completion of later interconnect phases. Omit original peers and keys.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 9 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
