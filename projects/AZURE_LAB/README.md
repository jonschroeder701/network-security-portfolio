# Azure Network Security & Hybrid Networking Lab

**A 14-day, hands-on Azure networking and security portfolio project** — Azure Virtual Networks, hub-and-spoke transit, user-defined routes, network segmentation, private DNS, Private Endpoint, managed identities, Azure Firewall, VPN/BGP, internal load balancing, Network Watcher, troubleshooting, and Bicep.

> **Scope and provenance.** This is a personal learning environment, not an employer deployment. The core network and Day 13 restoration tests were observed in Azure CLI output. 

## At a glance

| Item | Implementation |
| --- | --- |
| Azure region | East US 2 |
| Main resource group | `rg-azlab-core` |
| Core architecture | Hub-and-spoke; **three VNets**, **three Ubuntu VMs**, no direct app-to-data peering |
| Hub NVA | `vm-nva` (`10.10.1.4`), Azure NIC + Linux IP forwarding |
| Application | `vm-app` (`10.20.1.4`) to `vm-data` (`10.30.1.4`) on TCP 8080 |
| Routing | `rt-app` sends `10.30.0.0/16` to NVA; `rt-data` sends `10.20.0.0/16` to NVA |
| Segmentation | `nsg-data`: `AllowAppWeb` priority 200, `DenyOtherApp` priority 300 |
| Private DNS | `data.lab.internal → 10.30.1.4`, TTL 30 seconds |
| Blob Private Endpoint | `10.20.2.4` in `snet-pe`; normal storage hostname remains in use |
| Blob authorization | System-assigned identity on `vm-app`, container-scoped Blob Data Reader |
| Final verified application read | HTTP 200, response `vm-data` |
| Final verified blob read | HTTP 200, `Azure private storage lab succeeded` |
| Cost posture | Three VMs **deallocated** at the end of Day 13; storage and networking resources may remain billable |

## Architecture

![Azure hub-and-spoke network diagram](ARCHITECTURE/hub-spoke.svg)

The two spokes communicate *through* a Linux forwarding VM in the hub. The storage Private Endpoint is in the app VNet; DNS resolves the ordinary blob service name to a private IP. Azure Firewall, two VPN gateways with BGP, and a second web backend/load balancer were temporary modules and were removed after evidence collection.

For editable diagrams, see [`ARCHITECTURE/`](ARCHITECTURE/README.md).

## Practical accomplishments

- **Peering and transit:** verified non-transitive VNet peering, configured bidirectional UDRs and forwarding, inspected NIC effective routes and Network Watcher next hop.
- **Security controls:** configured stateful NSG segmentation, deliberately introduced a higher-priority deny, checked the matching rule with IP Flow Verify, and restored the policy.
- **Name resolution and Private Link:** built private DNS zones and VNet links, demonstrated a wrong A record, configured a Blob Storage Private Endpoint, disabled public access, and authenticated with managed identity.
- **Troubleshooting:** examined a wrong next hop, missing subnet route-table association, NSG precedence, DNS mismatch, authorization denial, stopped guest service, VM agent dependencies, BGP blackhole scenario, NVA capture filters/timing, and residual billing.
- **Optional modules:** configured Azure Firewall policy and logging; performed VPN Gateway/BGP control-plane exercises; built and cleaned up a two-backend internal Load Balancer.
- **Infrastructure as code:** validated, previewed, deployed, modified, and removed a **small isolated Bicep practice VNet and NSG**. The complete 14-day topology was **not** deployed by Bicep.

## Evidence highlights

| Observation | Evidence / result |
| --- | --- |
| Effective app-to-data next hop | `VirtualAppliance 10.10.1.4` from `nic-app` / Network Watcher |
| Effective data-to-app return route | `10.20.0.0/16 → 10.10.1.4` on `nic-data` |
| Private DNS after repair | `data.lab.internal → 10.30.1.4` |
| App availability after repair | `curl http://data.lab.internal:8080/` returned `vm-data` |
| Storage authorization after restoration | Managed-identity read returned HTTP 200 and known blob content |
| Day 12 isolated IaC group | `rg-azlab-iac` absent after cleanup |
| Day 8 firewall group | `rg-azlab-fw` absent after cleanup |
| Day 9 VPN gateway/connection inventory | Empty; only basic VNets and NSGs remained |
| Day 13 VM allocation | All three core VMs reported `VM deallocated` |

The [evidence directory](EVIDENCE/README.md) currently contains hundreds of original screenshots and selected exports. These are not automatically considered safe for redistribution or technical acceptance. Review identity, billing and resource identifiers before reusing any image; see [publication review](../../docs/SECURITY_REVIEW.md).

## Documentation

- [Documentation index](DOCS/README.md)
- [Architecture and packet paths](DOCS/architecture.md)
- [Configuration and implementation details](DOCS/implementation.md)
- [Validation plan and final results](DOCS/validation.md)
- [Day-by-day completion notes](DOCS/day-by-day.md)
- [Troubleshooting case studies](DOCS/LAB%2013%20-%20troubleshooting.md)
- [Private DNS, Private Endpoint and RBAC](DOCS/LAB%2007%20-%20private-storage.md)
- [Optional Azure Firewall module](DOCS/LAB%2008%20-%20azure-firewall.md)
- [VPN/BGP module and actual limitation](DOCS/LAB%2009%20-%20vpn-and-bgp.md)
- [Internal load balancing](DOCS/LAB%2011%20-%20load-balancer.md)
- [Bicep and governance](DOCS/LAB%2012%20-%20iac-and-governance.md)
- [Hybrid architecture study](DOCS/LAB%2010%20-%20hybrid-architecture.md)
- [Operations and day-14 demo](DOCS/LAB%2014%20-%20cleanup-operations-and-demo.md)
- [Cost controls, teardown and verification](DOCS/cost-and-teardown.md)
- [Security, limitations and production considerations](DOCS/security-and-limitations.md)
- [Evidence register](EVIDENCE/README.md)

## Reproducible components

- [`EVIDENCE/LAB%2012%20-%20BICEP%20IaC/network.bicep`](EVIDENCE/LAB%2012%20-%20BICEP%20IaC/network.bicep): the Day 12 **isolated practice** template, reproduced from the guide. Verify this against the saved original file before calling it an exact copy of the deployed artifact.
- [`SCRIPTS/`](SCRIPTS/README.md): Bash commands to inspect the environment, verify core networking, test private storage, start/deallocate VMs, and inventory costs. Most checks require an existing subscription and deployed lab.

## Status and teardown

The final **recorded** state after Day 13 was: expected UDRs and subnet associations restored, DNS and NSG restored, application and managed-identity blob reads successful, temporary costly services removed, and three VMs deallocated. **Core lab teardown is deferred** until after the final demonstration/interview; the documentation includes guarded cleanup steps. Do not infer that all remaining resource charges have stopped.

## Published evidence and original source preservation

The publicly highlighted evidence consists of **four selected, re-encoded and visually reviewed screenshots**. They cover managed-identity access to Blob storage, application reachability, VPN/BGP control-plane observations, and load-balancer/backend verification:

**[Browse sanitized Azure screenshot evidence](PUBLIC_EVIDENCE/README.md)**

The complete original collection—**304 screenshots**, historical exported data, documentation, and a pre-cleanup Git history bundle—is recoverable from the [encrypted Archived@ source backup](../../Archived@/azure-originals-encrypted/README.md) using the owner's separately held private key. The original binary files are not needed for reviewing the current published project and are removed from its active evidence folder. Historical copies in old commits, pull requests, forks, and caches require separate remediation.
