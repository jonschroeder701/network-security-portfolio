# P20 — Regional container-platform network rollout

**Status as of October 18, 2026:** Network design delivered; five-region rollout reported.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Provide segmented management, node, service and ingress networking for a new regional application platform alongside legacy services.

## My contribution

Designed VLANs, subnets, routing and firewall requirements for go-live; mapped central/cloud dependencies and coordinated staged application-origin transition.

## Supported outcome

Network design and implementation are supported by active VLAN/SVI snapshots, with a later update reporting five regional environments exclusively on the new platform. Kubernetes/software installation and every individual requirement’s acceptance are not implied.

## Engineering details

- Six roles are preserved: ALB management, management nodes, management services, cluster VIPs, workload nodes and workload services.
- Three captured sites show six platform SVIs each, all up/up: 18 observations, not 18 unique role types.
- Twelve DHCP helper statements occur across six node SVIs; these are relay statements, not twelve DHCP servers.
- Service/data roles are not automatically Kubernetes pod/service CIDRs; CNI and overlay details are not established.
- Cloudflare steering, public-origin/NAT identity, default routes and application tests were separate cutover gates.
- Registry, identity, monitoring and partner requirements required functional-owner review; broad platform success does not certify every pending worksheet row.

## Remaining evidence

Need final per-region acceptance, NAT/source identity and selected platform/CNI details only if a reproducible deployment is desired.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 8 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)

## Individual ingress and dependency-path verification (consolidated case study)

The supplemental case explains the distinction between successful DNS/weighted steering and **direct testing of each of four origin IP paths**. It describes implemented VLANs/SVIs, relay on relevant node networks, FQDN-based dependency policy and validation across the four origins. Its eight-slot origin/HA worksheet is intentionally **not** evidence of eight successful executed tests; the supported record is the four-origin check. A successful network handoff does not establish authorship of the Kubernetes/Tanzu application installation.

Preserved sources: [original account](../../Archived@/pre-consolidation/projects/container-platform-network/README.md), [low-level design decisions](../../Archived@/pre-consolidation/projects/container-platform-network/engineering-notes.md), [origin coverage worksheet](../../Archived@/pre-consolidation/projects/container-platform-network/origin-coverage.csv), [synthetic site-role YAML](../../Archived@/pre-consolidation/projects/container-platform-network/site-roles.yaml), and [validation boundary](../../Archived@/pre-consolidation/projects/container-platform-network/validation.md).

## Engineering deep dive

[Detailed architecture and LLD decisions](engineering-design.md) · [Implementation and acceptance runbook](engineering-runbook.md) · [Read-only CLI reference](operational-checks.cli.txt)
