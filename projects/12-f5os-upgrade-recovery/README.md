# P12 — F5OS upgrade, authentication and optic recovery

**Status as of October 18, 2026:** Rollback, retry and link recovery completed.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Upgrade rSeries host software while maintaining service on the HA counterpart and recover from host/tenant and link failures.

## My contribution

Performed host upgrade work, kept tenants stopped during host upgrade, engaged F5 support for rollback, corrected a Remote GID conflict, retried successfully and replaced incompatible optics onsite.

## Supported outcome

Later evidence confirms vendor-assisted recovery/rollback, successful retry and F5 optic replacement restoring links and tenants. This supersedes the earlier unresolved-upgrade snapshot.

## Engineering details

- The request records F5 platform software 1.7.0-8741 to 1.8.4; this is not a BIG-IP TMOS upgrade claim.
- Authentication-backend success did not guarantee a usable GUI/shell session. Local, SSH, GUI and tenant-console checks were separated.
- Production remained on the untouched HA host during the documented failed attempt; blanket all-service zero downtime is not established.
- Third-party 40G optics failed in the observed platform/code combination. The case does not establish universal vendor compatibility rules.
- A separate Starting/Pending tenant incident with sandbox/authorization errors lacks a conclusive root cause and is not automatically explained by this recovery.

## Remaining evidence

Need final per-host software/tenant/HA outputs and exact acceptance scope. No definitive universal platform-service root cause is supplied.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 1 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
