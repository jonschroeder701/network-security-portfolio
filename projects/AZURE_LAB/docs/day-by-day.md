# 14-day lab execution record

This document summarizes **what each day was designed to accomplish** and the lab completion. 

| Day | Topic | Implementation / result |
| ---: | --- | --- |
| 1 | Account, budget, Cloud Shell | Personal Azure environment; budget/cost controls; CLI bootstrap and provider registrations |
| 2 | Network and VMs | Hub, app and data VNets; NSGs; private NICs; three Linux VMs and VM agent operations |
| 3 | Peering | Hub-to-spoke peering in both directions; observed that peering alone is not spoke-to-spoke transit; HTTP test server |
| 4 | NVA routing | Azure NIC forwarding and Linux forwarding; symmetric UDRs; IP/route validation and failure/repair |
| 5 | Network segmentation | TCP 8080 allow, lower-priority catch-all deny; IP Flow Verify; higher-priority `BreakWeb` fault; service-state isolation |
| 6 | Private DNS | `lab.internal`, VNet links, `data` A record and wrong-address recovery; hybrid DNS design review |
| 7 | Private Blob Storage | Private Endpoint, private DNS, disabled public access, managed identity, scoped `Storage Blob Data Reader`; data read |
| 8 | Azure Firewall | Short-lived firewall and policy/logging exercise; network/application rules, rule behavior; paid service removed |
| 9 | VPN and BGP | Two gateways and adapted BGP control-plane test; subnet `/32` `None` blackhole; right workload VM intentionally omitted due to quotas; gateways removed |
| 10 | Hybrid architecture | ExpressRoute, VPN, Virtual WAN, Palo Alto and Private Endpoint inspection **design work**, not production ExpressRoute deployment |
| 11 | Internal Load Balancer | Backend pool, port 8080 health probe, 30-request distribution, backend failover and cleanup |
| 12 | IaC & governance | Isolated Bicep VNet/NSG, validate/what-if/deploy, parameterized subnet change, delete-lock test, cleanup |
| 13 | Troubleshooting | Ten scenarios; final network, DNS, policy, app and blob-state verification; evidence archive and compute deallocation |
| 14 | Demo & portfolio | End-to-end narrative, technical questions, documentation, publishing plan and deferred final teardown |

## Milestone observations

The Day 11 load balancer distributed 30 example requests between `vm-data` (23) and `vm-web2` (7) during one test. Both backend VMs answered HTTP 200 after an initial Run Command race was addressed. The temporary load balancer, second VM/NIC/public IP and second OS disk were deleted.

The Day 12 Bicep `first-build` and `subnet-change` deployments succeeded. An unchanged NSG and provider-normalized `privateEndpointVNetPolicies` output produced a `what-if` difference that was not a substantive pending subnet or security rule change. The lock correctly prevented resource group deletion until removed. The group's eventual absence was verified after Cloud Shell authentication recovered.

Day 13's final state was verified by CLI: correct user routes, subnet route table IDs, private DNS, NSG priorities, application HTTP response, blob HTTP 200, and deallocated core VM states.

