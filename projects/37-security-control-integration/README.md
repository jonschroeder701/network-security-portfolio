# P37 — Security-control and authorized assessment enablement

**Status as of October 18, 2026:** Mixed implemented controls and request scope.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Enable approved security tools and restrict network access without confusing network integration with assessment execution.

## My contribution

Handled malicious-App-ID controls, threat-profile corrections, restricted-source policies and approved scanner/EDR/assessment connectivity.

## Supported outcome

An enterprise App-ID block-list rollout was later confirmed without reported outages. Fourteen tagged change records include additional planned/canceled/blocked validation work; they are not fourteen completed security deployments.

## Engineering details

- Rapid7, NodeZero, CrowdStrike and Cribl/Wiz appear as network dependency context.
- More-than-forty legacy public endpoints describes a source-restriction request scope, not verified implementation or attack reduction.
- Azure EDR validation was blocked while endpoint agents were not installed despite expected firewall allowance.
- Assessment enablement does not establish penetration-test execution, detection authorship or compliance certification.

## Remaining evidence

Need final per-control acceptance and application-owner signoff for specific records. Avoid invented attack-blocking or risk-reduction metrics.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 14 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
