# Azure lab validation and evidence boundaries

[Azure lab overview](../README.md) · [Implementation](implementation.md) · [Fault-isolation cases](LAB%2013%20-%20troubleshooting.md) · [Evidence precautions](../EVIDENCE/README.md)

This page summarizes **results already documented** in the Azure lab's README, daily record and implementation notes. It is not a fresh re-run of Azure resources.

| Test area | Recorded result | What it demonstrates / does not establish |
| --- | --- | --- |
| Spoke-to-spoke routing | App NIC selected `VirtualAppliance 10.10.1.4` for `10.30.0.0/16`; data side carried a return UDR to the same Linux NVA | Effective routing and a successful application flow; not production HA or firewall threat inspection |
| Application reachability | `curl http://data.lab.internal:8080/` returned `vm-data` | End-to-end service reachability after restoration, not authentication or load testing |
| NSG rule precedence | Higher-priority temporary deny was introduced, verified and removed | Controlled policy behavior; not a full security assessment |
| DNS repair | `data.lab.internal` returned `10.30.1.4` after correction | Internal name resolution; TTL/cache behavior remains client-dependent |
| Blob private access | Managed identity read from Blob returned HTTP 200 with known test content | DNS, private transport and data-plane RBAC working for the tested identity/object |
| VPN/BGP module | Two gateways, peering and route experiments recorded; temporary VPN assets removed | Control-plane exercise only; no right-hand workload VM and no end-to-end test to that host |
| Internal Load Balancer | One 30-request sample hit both backends (23 and 7); cleanup documented | Backend selection and one bounded failover exercise, not a distribution SLA |
| Bicep practice | Separate VNet/NSG template validated/deployed/changed; resource group later absent | A limited IaC experiment, **not** automation of the three-VNet core lab |
| Final resource state | Three core VMs reported deallocated after Day 13 | Compute stopped then; storage, public IPs and other retained assets might still bill |

## Recheck before demonstrating the lab

1. Confirm the correct subscription and intended resource group before any start or deletion.
2. Review current billing/resource inventory; the last documented state is historical.
3. Verify route-table association, effective routes and the two guest forwarding layers.
4. Confirm NSG priority/order and the DNS A record.
5. Test service response, then Blob access independently of network connectivity.
6. Capture fresh results with account identifiers and secrets redacted before publication.

The recorded final observations support the outcomes above. They do not establish that these resources are still deployed or healthy on today's date.
