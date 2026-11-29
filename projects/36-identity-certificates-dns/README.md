# P36 — Identity, certificate and administrative-access dependencies

**Status as of October 18, 2026:** Recurring workstream; scoped outcomes.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Maintain authenticated network/administrative access while preserving least privilege and accurate DNS/directory dependencies.

## My contribution

Handled SAML and certificate changes, User-ID/domain-controller requirements, AAA routing, role-permission diagnosis and staged removal of unused authentication objects.

## Supported outcome

34 tagged records preserve specific work. An August 3, 2026 personal note confirms deletion of two unused authentication profiles, an IdP profile and metadata certificate after reference checks; deferred tenant migration remains separate.

## Engineering details

- Privileged-role testing added prerequisite permissions incrementally and removed ineffective changes; final complete privilege state is not supplied.
- Weekly Ansible password rotation was a design intent, not proven authored/deployed automation.
- DNS work includes regional forwarding, reverse lookups and directory dependencies; network enablement is not ownership of the whole identity platform.
- Certificate work distinguishes CSR/chain/profile/client-trust stages, canceled renewals and application-port validation.
- LDAP/LDAPS requests were narrowed using existing groups rather than adding redundant destination scope.

## Remaining evidence

Need final role matrices, certificate trust checks and ownership-confirmed renewal/rotation evidence for specific requests.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 34 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
