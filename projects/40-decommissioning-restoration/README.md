# P40 — Dependency-aware decommissioning and restoration

**Status as of October 18, 2026:** Recurring operations; reversals preserved.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Retire systems without leaving stale network references or removing access to systems still required.

## My contribution

Reviewed ARP and cross-platform dependencies, prepared/implemented cleanup and handled controlled restoration when retirement decisions changed.

## Supported outcome

Twenty-three tagged records include decommission and corrective restoration work. Separate requests restored four servers and eight UAT application servers; these are reversals, not new deployments.

## Engineering details

- The workflow spans two Panorama estates, five FortiManager instances, F5, SolarWinds, Infoblox and physical switch ports.
- Firewall/object cleanup precedes DNS/IPAM cleanup; no ping/ARP response alone proves an address can be reclaimed.
- Request scopes include application/SQL servers, routers, legacy firewalls and superseded Internet/VPN devices; overlapping counts are not a lifetime unique total.
- Physical isolation can retain power for reversibility before final removal.
- Wipe/recycle plans are not proof of certified media sanitization or recycler receipt.

## Remaining evidence

Need owner-approved final retirement/restore state, dependency acceptance and disposal receipts only where those claims are needed.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 23 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
