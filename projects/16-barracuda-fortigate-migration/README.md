# P16 — Regional Barracuda-to-FortiGate migration

**Status as of October 18, 2026:** Performed migration and hardening; acceptance limits.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Replace legacy regional firewalls while preserving service dependencies and reducing overly broad policy.

## My contribution

Assessed legacy rules, tightened any/any access, redeployed retained policy using FortiManager metavariables, authored staged plans and personally staged/verified Cisco connections at initial sites.

## Supported outcome

Personal policy migration and hardening are confirmed. Later snapshots show replacement ports connected and successful specific routing repairs. Exact full-fleet acceptance, downtime and every unresolved worksheet requirement are not established.

## Engineering details

- Five site entries and ten FortiGate 80F serial entries support two-appliance planning per site. Original serials and site names are excluded.
- Two WAN underlays and four IPsec overlays toward two headends support the reviewed design; core Cisco switches retain primary routing.
- Six ordered provisioning templates cover interfaces, routing, VPN, SD-WAN, system and authentication. The supplied templates are attributed to the author under the October 21 ownership clarification; the working session also records a metavariable correction.
- The reviewed SD-WAN design has six members, three custom zones and three health checks. These are design scope, not independent acceptance results.
- Legacy NAT/public-origin mappings, default-route changes, IPsec/BGP propagation and Cloudflare validation require coordinated gates.
- An initially overlooked legacy integration was later found active and retained in a revised design; this is a useful requirements correction, not a reason to omit it.

## Remaining evidence

Need final per-site acceptance, normalized policy/NAT mapping, AAA/logging confirmation and year/completion meaning for undated target dates.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 51 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)

[Additional engineering view](migration-dependencies.md)
