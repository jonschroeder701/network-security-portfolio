# P10 — Reusable FortiManager policy and Central NAT compatibility

**Status as of October 18, 2026:** Compatibility issue resolved.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Reuse policy blocks across packages while respecting package configuration and NAT semantics.

## My contribution

Selected policy blocks, investigated a package-setting mismatch, recreated compatible blocks for Central NAT context and successfully created policy sections.

## Supported outcome

Later evidence confirms compatible block recreation resolved the Central NAT mismatch. This is scoped policy reuse and troubleshooting, not a measured enterprise-wide standardization benefit.

## Engineering details

- A block succeeded in some packages and failed in another with Central NAT enabled.
- Changing a package NAT mode is not a harmless shortcut for resolving a mismatch; review the existing NAT representation.
- FortiManager 7.6.4 and 7.4.6 appear in separate source contexts and do not establish an upgrade sequence.
- DNS database purge and SAML-reference install-preview incidents remain distinct evidence, not closed by the policy-block fix.

## Remaining evidence

No full fleet rollout, saved-hours measurement or final state of every separate install-preview incident is supplied.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 0 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
