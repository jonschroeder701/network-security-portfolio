# Documentation index

This portfolio is organized as **architecture → deployment → proof → failure/recovery → operations**.

| Read this | To understand |
| --- | --- |
| [Architecture](architecture.md) | VNet topology, CIDRs, transit flow, return flow, security boundaries |
| [Implementation](implementation.md) | Resource inventory, configuration and CLI patterns |
| [Validation](validation.md) | Test matrix and last-known-good results |
| [Day-by-day notes](day-by-day.md) | Scope and learning outcome for each of the 14 days |
| [Troubleshooting](troubleshooting.md) | Ten diagnostic exercises and three interview-ready case studies |
| [Private storage](private-storage.md) | DNS, Private Endpoint, IMDS, managed identity and data RBAC |
| [Azure Firewall](azure-firewall.md) | Temporary Firewall policy and log exercise |
| [VPN and BGP](vpn-bgp.md) | Adapted four-vCPU lab, BGP evidence and /32 blackhole |
| [Load Balancer](load-balancer.md) | Health probe, two backend servers, failure and cleanup |
| [Bicep](iac-and-governance.md) | Isolated declarative practice, parameters, deployment/what-if, lock |
| [Hybrid design](hybrid-architecture.md) | ExpressRoute vs VPN, Virtual WAN, Palo Alto options (design-only) |
| [Operations/demo](operations-and-demo.md) | Safe start/test/stop and interview demonstration |
| [Costs and teardown](cost-and-teardown.md) | Billable remnants, guarded disposal and cost verification |
| [Limitations/security](security-and-limitations.md) | What was tested, not tested, and production hardening |
| [Evidence register](../evidence/README.md) | Screenshot checklist and publication review |

**Evidence language:** “Observed” means that a result appeared in supplied command output. “Recorded in guide” means documented by the project owner. “Expected” means a test criterion, not a claimed observation.
