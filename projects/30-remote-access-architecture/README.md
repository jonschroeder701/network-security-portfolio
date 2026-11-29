# P30 — Remote-access architecture with constrained addressing

**Status as of October 18, 2026:** Requirements / investigation; acceptance missing.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Provide controlled remote administration to application, infrastructure and lights-out targets within legacy addressing and physical-access constraints.

## My contribution

Gathered requirements, reviewed core/access configuration, coordinated security/systems/field-services input and examined approval, NAT and kill-switch dependencies.

## Supported outcome

Design and collaborative path analysis are supported. A final redesigned production architecture and a separate origin-dependent RDP incident lack closure.

## Engineering details

- Core SVIs/ACLs and Layer 2 top-of-rack roles are distinct.
- An interface in access mode remains an access port even if residual trunk-allowed lines appear in its configuration.
- Portal, gatekeeper/control component and target host have different identities; a proxy address is not necessarily the actual host address.
- Dual-NIC and single-NIC endpoints require different assumptions. ASA, NAT/hairpin and dedicated-vSwitch arrangements were alternatives, not all deployed.
- Site approval, physical kill switch and recovery access are requirements beyond firewall rules.

## Remaining evidence

Need final approved topology, endpoint ownership, addressing/NAT decisions, physical verification and successful origin-specific tests.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 0 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
