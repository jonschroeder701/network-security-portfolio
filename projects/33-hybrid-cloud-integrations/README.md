# P33 — Hybrid-cloud and application-network integrations

**Status as of October 18, 2026:** Recurring workstream; record-specific outcomes.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Translate application requirements into scoped network access across on-premises, regional, Azure, AWS and SaaS paths.

## My contribution

Created/handled changes, clarified source/destination/service requirements, identified enforcement points, implemented specific policies and coordinated application-owner testing.

## Supported outcome

The ledger contains 126 tagged records with varied status. Explicit examples include a PostgreSQL policy implementation on August 12, 2026 and a ServiceNow API App-ID addition; other requests are planned, canceled or awaiting acceptance.

## Engineering details

- Connected technologies include AKS, Cassandra, registries, private AWS endpoints, business APIs, reporting gateways, SMTP/SFTP and automation services.
- For a private AWS workshop, network scope was GlobalProtect DNS to an inbound resolver and HTTPS to a private endpoint; another engineer built the VPC.
- Network access for Python, Ansible or Jenkins is not authorship of applications, playbooks or pipelines.
- A broad browser migration-host request was narrowed to one host and RDP/3389 after clarification.
- Twenty-node, fifteen-node and nine-node Cassandra request populations may overlap; do not add them into a fleet total.
- The Airflow/PostgreSQL cross-cloud request was paused/canceled despite partial infrastructure setup.

## Remaining evidence

Per-record close notes and application acceptance remain missing for many requests. This thematic group is not one formally named 126-change project.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 126 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
