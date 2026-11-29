# P25 — Prisma DLP/CASB and access-agent onboarding

**Status as of October 18, 2026:** Participation / pilot planning; rollout unverified.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Coordinate new access-agent and data-security capabilities across network, endpoint and information-security teams.

## My contribution

Participated in the October 15, 2026 SCM deployment-onboarding session and contributed network/VPN integration context.

## Supported outcome

Onboarding participation is confirmed. Final pilot population, enforcement results and rollout completion are not established; the group implementation task is not a personally completed task.

## Engineering details

- Network engineering owns VPN/network integration; endpoint management owns client removal/deployment through Intune; Information Security owns DLP rules and alerts.
- The planned agent would also replace GlobalProtect in scope; that is an intent, not a completed client replacement.
- Test profiles, production-tenant proof of concept, installer/pilot work and QUIC inspection considerations appear in planning.
- Do not transfer the logging incident’s Cloud Services plugin version into the agent or DLP component version.

## Remaining evidence

Need approved pilot scope, tenant/build inventory, install results and positive/negative DLP/CASB acceptance with correct team attribution.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 0 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
