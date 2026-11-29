# P35 — Monitoring and log-transport network integration

**Status as of October 18, 2026:** Mixed implementation and requested work.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Provide reliable application/telemetry paths while distinguishing transport, load-balancer behavior and receiver visibility.

## My contribution

Authored coordinated F5/firewall plans, investigated session/transport behavior and enabled monitoring/logging dependencies across regional and cloud environments.

## Supported outcome

27 records are tagged. An earlier UDP-session clear restored matching/forwarding; the separate October 2026 TCP 5014 loss incident remains open in P24.

## Engineering details

- The 2025 Cribl service used a three-member pool with a TCP-to-UDP 5032 correction; it is distinct from TCP 5014 in 2026.
- Plans include source-to-VIP and VIP-to-worker policy, naming/DNS alignment and testing before App-ID refinement.
- Additional dependencies include FortiAnalyzer, Loggly, Fluentd/Elasticsearch, Grafana/Prometheus, DPA, Dynatrace and Cribl/Wiz.
- X-Forwarded-For insertion requests concern HTTP client identity, not proof of downstream trust configuration or header consumption.
- A validation URL reaching an alternate site is not a completed disaster-recovery test.

## Remaining evidence

Need per-service transport acceptance and final X-Forwarded-For trust/consumption checks. Platform access does not establish dashboard or monitoring-software authorship.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 27 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
