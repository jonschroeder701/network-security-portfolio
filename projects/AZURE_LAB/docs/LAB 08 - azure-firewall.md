# Day 8 — Azure Firewall policy and logs

This was a **temporary paid module**, separate from the default Linux NVA topology. The firewall resource group `rg-azlab-fw` was ultimately deleted (verified `false` by `az group exists`). Screenshots exist in the user's local evidence collection; review and sanitize before publishing them.

## Learning objectives

- Deploy Azure Firewall and a supporting network in an isolated, time-boxed exercise.
- Configure a network rule collection for narrow private TCP 8080 traffic.
- Inspect resource-specific logs through a short-lived Log Analytics workspace.
- Contrast network rules with FQDN/application rules; analyze precedence.
- Temporarily redirect the app and data UDRs to the firewall's private IP, validate, and revert to `10.10.1.4`.

## Architecture and scope

The guide used `vnet-fw` (`10.40.0.0/16`) and `AzureFirewallSubnet` (`10.40.0.0/26`). Azure Firewall provided managed policy inspection during this module; it was not the permanent network appliance. The core lab's Linux NVA was restored as the UDR next hop afterward.

## Validation approach

1. Confirm application DNS and the actual traffic source/destination.
2. Before testing policy, confirm `vm-app`'s selected next hop is the firewall's private IP.
3. Make a new `curl http://10.30.1.4:8080/` connection.
4. Correlate with Azure Firewall network-rule logs for source, destination, port, action and test UTC time.
5. Temporarily deny in an intentionally narrow rule, establish a new flow, observe denial, restore allow.
6. For FQDN egress, distinguish application rule matching from a broad network allow for TCP 443.

Sample resource-specific Log Analytics query (table availability depends on diagnostic configuration):

```kusto
AZFWNetworkRule
| where TimeGenerated > ago(1h)
| where SourceIp == '10.20.1.4'
| where DestinationIp == '10.30.1.4' and DestinationPort == 8080
| project TimeGenerated, SourceIp, DestinationIp, DestinationPort, Action
| order by TimeGenerated desc
```

## Tear-down and postconditions

- Restore `rt-app/ToDataViaNva` and `rt-data/ToAppViaNva` to the Linux NVA IP `10.10.1.4`.
- Remove temporary firewall-specific UDRs (especially temporary default routes).
- Delete temporary Firewall, public IP and workspace resources as intended; verify resource group absence.
- Keep screenshots showing the Azure Firewall creation, rule collections, diagnostic configuration and logs; sanitize identifiers.

**Limitations:** A short policy test is not a production Azure Firewall deployment, high-availability design or throughput benchmark. Log ingestion is delayed, so an empty query immediately after a flow is not automatically proof the flow bypassed inspection.
