# P05 — Prisma Browser and Explicit Proxy delivery

**Status as of October 18, 2026:** Core delivery completed; hardening follow-up.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Provide off-network access to internal applications through managed browser and proxy controls.

## My contribution

Implemented routing, SCM browser/data controls, Explicit Proxy policy and downstream firewall dependencies; troubleshot DNS, PAC routing, trust, decryption and HTTP authentication.

## Supported outcome

The full Browser/Explicit Proxy stack was later confirmed completed. Specific DNS, decryption, Azure Portal, PAC and Apache authentication fixes were verified. Additional group normalization, infrastructure rules and temporary catchall removal remained follow-up work.

## Engineering details

- Bulk-adapted Mobile User policy, then renamed, hardened and organized Explicit Proxy rules rather than assuming identical requirements.
- Off-network internal DNS resolution and proxy routing must be evaluated together; home-router DNS observations exposed the original failure path.
- Azure Portal remediation involved internal-DNS scope, PAC and decryption settings at different stages; do not invent one exclusive cause.
- Enabled HTTP authentication in SCM for a specific Apache application.
- Scoped media-routing exceptions were coordinated across Browser customization, PAC and GlobalProtect exclusions and tested.
- The included PAC is a new minimal synthetic example, not the production PAC or proof of a new endpoint rollout.

## Remaining evidence

Need final post-hardening rule export/acceptance if documenting complete catchall removal. Browser behavior and application permissions remain distinct.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 13 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
