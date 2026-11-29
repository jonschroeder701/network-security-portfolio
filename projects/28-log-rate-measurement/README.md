# P28 — Panorama log-rate measurement and automation

**Status as of October 18, 2026:** Author-confirmed measurement work; final collector artifact missing.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Replace isolated capacity snapshots with a time series for logging decisions.

## My contribution

Worked with a colleague on five-minute measurements for two Panorama environments, API/Ansible troubleshooting, alternative SNMP discovery and Grafana review.

## Supported outcome

Weekly notes describe collection setup and a two-week observation plan. The final production playbook, approved OID/API mechanism, scheduler and exported time series are not recovered in this package; ownership of the supplied work is confirmed by the author; complete collection coverage is not established.

## Engineering details

- The working session encountered an unavailable panos_api_key module/collection and an operational API error saying debug was unavailable to XML API clients.
- The visible Grafana value 1,864 represented current VPN users, not log rate.
- Five-minute scheduling implies 288 expected samples/day/manager or 4,032 over 14 days when uninterrupted; these are calculated expectations.
- A new offline synthetic analyzer demonstrates timestamp validation, missing-sample detection and counter-reset handling without contacting production.

## Remaining evidence

Need final collector implementation, metric name/units, credentials design, timestamp semantics, error handling and real coverage export.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 0 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)

[Additional engineering view](measurement-quality.md)
