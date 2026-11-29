# P34 — Cross-platform connectivity troubleshooting

**Status as of October 18, 2026:** Mixed resolved, partial and open cases.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Isolate failures across policy, route, DNS, inspection, listener and application boundaries without treating every failed probe as a firewall problem.

## My contribution

Used traffic/session logs, App-ID/service matching, traceroute, DNS checks, connectivity probes and user-assisted application tests across multiple platforms.

## Supported outcome

59 records are tagged to this workstream. Examples include successful return-path correction, partial DPA testing and an AKS flow whose network closure did not establish overall application success.

## Engineering details

- A January 2025 routing correction was followed by successful user testing.
- PowerShell probes triggered FortiGate reconnaissance protection in one case, requiring actual-application testing.
- DPA non-Azure targets passed while Azure needed an additional hosted-firewall rule.
- Allowed sessions with no return traffic or server resets narrow investigation but do not automatically prove a remote fault.
- An SCCM case involved threat inspection on allowed traffic and corrected client/server direction.
- Additional bounded routing cases include a resolved OSPF MTU mismatch and successful DMVPN redistribution; the September 2025 Layer 2 incident remains open.

## Remaining evidence

Need per-incident root-cause/change/retest chains for open registry, RDP, multimedia, route-restoration and other requests.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 59 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)

[Additional engineering view](regional-management-recovery.md)

## Latest confirmed incident

[October 19 regional recovery](regional-recovery-2026-10-19.md): Prisma tunnel exclusions, site/data-center routes, traffic logging, private-tunnel HTTPS administration, TCP 541 and FortiManager source addressing. The user reported these issues fixed; a separate final GUI acceptance trace was not supplied.
