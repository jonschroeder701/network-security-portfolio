# Azure lab documentation index

[Azure lab overview](../README.md) · [Architecture drawings](../ARCHITECTURE/README.md) · [Evidence handling](../EVIDENCE/README.md)

The core lab is a **personal, hands-on environment**. Optional services were temporarily deployed and cleaned up; the Palo Alto/ExpressRoute/Virtual WAN integration material is a **design exercise**, not a production implementation.

| Document | What it covers |
| --- | --- |
| [Architecture](architecture.md) | Topology, subnet roles, routing and data paths |
| [Implementation](implementation.md) | Resource inventory and Azure CLI validation commands |
| [Validation](validation.md) | Final recorded outcomes, evidence boundaries and verification checklist |
| [Day-by-day record](day-by-day.md) | Days 1–14 and major observations |
| [Troubleshooting](LAB%2013%20-%20troubleshooting.md) | Ten diagnostics, deliberate failures and recovery |
| [Private storage](LAB%2007%20-%20private-storage.md) | DNS, Private Endpoint, managed identity and Blob RBAC |
| [Azure Firewall](LAB%2008%20-%20azure-firewall.md) | Temporary firewall policy and logging work |
| [VPN and BGP](LAB%2009%20-%20vpn-and-bgp.md) | Adapted gateway/BGP control-plane exercise and limitations |
| [Hybrid architecture](LAB%2010%20-%20hybrid-architecture.md) | Design-only ExpressRoute, Virtual WAN and Palo Alto integration |
| [Internal Load Balancer](LAB%2011%20-%20load-balancer.md) | Health probes, two backends, failure testing and cleanup |
| [Bicep](LAB%2012%20-%20iac-and-governance.md) | Isolated VNet/NSG template, deployment, what-if and lock |
| [Operations and demonstration](LAB%2014%20-%20cleanup-operations-and-demo.md) | Safe checks, demo and cleanup planning |
| [Cost and teardown](cost-and-teardown.md) | Billable remnants, deallocation and guarded disposal |
| [Security and limitations](security-and-limitations.md) | Tested controls, unimplemented production protections, scope |

**Evidence language:** *Observed* means a result is recorded in the supplied CLI/portal evidence; *documented* means the source guide states it; *expected* is a verification criterion, not a claim of execution. No screenshots are automatically endorsed for public redistribution.
