# Cost management, cleanup and teardown

## Last verified retained resources

Following Day 13, the three `Standard_F1alds_v7` core VMs were all **`VM deallocated`**. Three **attached Standard SSD OS disks**, two **Standard public IPv4 addresses**, one **Private Endpoint**, a **Standard LRS storage account**, private DNS zones, VNets, NSGs, route tables and Network Watcher remained. Compute allocation was stopped, but disk, public IP, Private Endpoint, storage and other usage-based meters may still incur charges.

The temporary Azure Firewall resource group and Bicep group were absent. Day 11's internal Load Balancer and second backend were absent. No VPN gateways or VPN connections remained in the Day 9 group; its basic VNets and NSGs remained.

## What costs while idle?

| Component | Idle behavior |
| --- | --- |
| Deallocated VM compute | Compute hours stop after deallocation completes |
| Managed OS disk | Capacity charge can continue |
| Standard public IPv4 | Public IP billing can continue |
| Private Endpoint | Endpoint-hour and data-processing charges may continue |
| Storage account | Stored bytes and operations may incur charges |
| Private DNS | Zone and query charges can apply |
| VNet and NSG objects | Generally no hourly object cost, but data-transfer and other service meters can apply |
| VPN Gateway / Azure Firewall | Paid services; verify deletion rather than assuming VM deallocation affects them |
| Log Analytics | Billing depends on ingestion/retention, even if workspace is no longer actively queried |

Do not use fictional cost figures. For actual dollars, use Azure Cost Management → Cost analysis, grouped by resource and date; reporting is delayed.

## Guarded teardown strategy

The `../SCRIPTS/teardown-lab.sh` script **does not execute deletion unless you enter an explicit confirmation phrase and opt in**. Review inventory, locks and subscription before using it. The script intentionally does not delete `NetworkWatcherRG`.

Manual path:

```bash
az account show --query '{Name:name,Id:id}' -o table
az resource list -g rg-azlab-core -o table
az lock list -g rg-azlab-core -o table
az group exists -n rg-azlab-fw
az group exists -n rg-azlab-iac
az group exists -n rg-azlab-vpn
```

After exporting evidence and deciding to permanently retire the lab, remove **only known disposable groups** after checking their resource inventory. Do not delete personal/employer resources, shared Network Watcher resources, or a group with an unexpected object.

```bash
# DESTRUCTIVE — only after independent review and explicit confirmation
az group delete -n rg-azlab-core --yes
az group exists -n rg-azlab-core
# Inspect rg-azlab-vpn separately before deleting its remaining basic VNets and NSGs.
```

## Verify completion

```bash
az resource list --query '[].{Group:resourceGroup,Name:name,Type:type}' -o table
az vm list -d --query '[].{Name:name,State:powerState}' -o table
az network public-ip list --query '[].{Name:name,Group:resourceGroup}' -o table
az group exists -n rg-azlab-core
```

Repeat Cost analysis after data arrives, including the following day. Budget alerts do not stop services. Remove a lab-only alert or budget only after confirming no further lab charges require monitoring.
