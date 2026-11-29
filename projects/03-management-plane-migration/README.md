# P03 — Management readdressing and F5 HA recovery

**Status as of October 18, 2026:** Completed phase; manager re-IP remains separate.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Move administrative addressing and authentication without losing device access or leaving dependent management systems inconsistent.

## My contribution

Changed management identity/addressing and authentication; coordinated DNS/IPAM, monitoring and manager updates; corrected FortiAuthenticator dependencies and rebuilt affected F5 trust relationships.

## Supported outcome

The broader Palo Alto/F5 phase was reported completed and tested. F5 trust/HA and GUI authentication were restored. Panorama’s own address change and an older-environment phase remained separate pending work.

## Engineering details

- The stated scope is 15 HA pairs / 30 Palo Alto and F5 members; F5 host and tenant layers make this different from a complete interface count.
- Dedicated ConfigSync/mirror and failover references must be checked separately from administrative access.
- F5 recovery included a new trust authority, member re-addition, directed synchronization, automatic sync and traffic-group ordering.
- FortiAuthenticator attributes and a static-route dependency were corrected to restore GUI login.
- A separate six-row older address mapping overlaps broader work and must not be added as six new devices.

## Remaining evidence

Individual DNS, NetBox, SolarWinds and manager completion receipts are not all present; no full disaster-recovery result is implied by management reachability.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 0 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
