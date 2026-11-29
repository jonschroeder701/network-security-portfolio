# P15 — VPN identity-tenant migration and fallback

**Status as of October 18, 2026:** Specific fixes completed; target migration deferred.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Change VPN identity-tenant dependencies without confusing transport, portal, SAML, gateway and application failures.

## My contribution

Diagnosed client/portal/SAML issues, compared metadata and return endpoints, corrected access dependencies and restored working authentication through a controlled three-service fallback.

## Supported outcome

Encountered issues were fixed and three VPN services reverted to a working original-tenant configuration. Final migration to the target tenant remained deferred for Entra synchronization.

## Engineering details

- Client pre-login WinHTTP 12030 failures occurred before a demonstrated SAML assertion rejection; trust checks and transport failures must remain distinct.
- Three overlapping firewall screenshots are not three independent end-to-end tests. Portal authentication does not establish gateway, tunnel or application success.
- A later encrypted packet capture demonstrated TCP/TLS exchange but did not reveal earlier encrypted application failures.
- Legacy authentication objects were later removed after reference checks. That cleanup does not prove the deferred target migration completed.
- A historical certificate-validation setting change is recorded as a recovery action, not recommended as a secure default.

## Remaining evidence

Need target-tenant synchronization completion, exact final approved trust settings and portal-to-business-operation acceptance. User migration totals and outage duration remain unknown.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 5 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)

[Additional engineering view](authentication-checkpoints.md)
