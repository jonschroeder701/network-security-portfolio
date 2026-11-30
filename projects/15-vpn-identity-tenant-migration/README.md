# P15 — Multi-phase GlobalProtect identity tenant migration and fallback

**Status:** Completed (author-confirmed November 2026). The October 18 source snapshot documented a temporary rollback and deferred target phase; those historical checkpoints are preserved below.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Change VPN identity-tenant dependencies without confusing transport, portal, SAML, gateway and application failures.

## My contribution

Diagnosed client/portal/SAML issues, compared metadata and return endpoints, corrected access dependencies and restored working authentication through a controlled three-service fallback.

## Supported outcome

An interim phase restored three VPN services to their working original-tenant settings while a directory synchronization dependency remained unresolved. **The overall migration was subsequently completed once the infrastructure team enabled IGT Entra ID to synchronize the necessary groups with Everi Active Directory**, as confirmed by the project engineer in November 2026. A related [four-VPN firewall-side cutover case](../49-remote-access-identity-cutover/README.md) describes the acceptance and fallback method. The three-service rollback and four-VPN cutover refer to phases/scope observations within the same migration; they must not be added together as seven migrations.

## Engineering details

- Client pre-login WinHTTP 12030 failures occurred before a demonstrated SAML assertion rejection; trust checks and transport failures must remain distinct.
- Three overlapping firewall screenshots are not three independent end-to-end tests. Portal authentication does not establish gateway, tunnel or application success.
- A later encrypted packet capture demonstrated TCP/TLS exchange but did not reveal earlier encrypted application failures.
- Legacy authentication objects were later removed after reference checks. That historical cleanup alone did not prove the migration complete; final completion was separately confirmed by the engineer after IGT Entra/Everi Active Directory group synchronization was established.
- A historical certificate-validation setting change is recorded as a recovery action, not recommended as a secure default.

## Remaining evidence

Target-tenant group synchronization and eventual overall completion are now engineer-confirmed. The original detailed authentication/certificate configuration, exact migration completion date, per-VPN final acceptance artifacts, user migration totals, and outage measurements remain unpublished or unverified. Do not infer a full user census or measured outage time from the portfolio.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 5 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)

[Additional engineering view](authentication-checkpoints.md)

## Engineering deep dive

[Detailed architecture and LLD decisions](engineering-design.md) · [Implementation and acceptance runbook](engineering-runbook.md) · [Read-only CLI reference](operational-checks.cli.txt)

## Independent engineering exercise

[Independent identity and application acceptance test matrix](identity-validation-lab.md).
