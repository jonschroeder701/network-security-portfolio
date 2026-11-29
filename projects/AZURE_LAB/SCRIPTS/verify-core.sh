#!/usr/bin/env bash
set -euo pipefail
RG="${RG:-rg-azlab-core}"
"$(dirname "$0")/check-context.sh"
echo '=== APP UDR ==='
az network route-table route show -g "$RG" --route-table-name rt-app -n ToDataViaNva --query '{Prefix:addressPrefix,NextHop:nextHopIpAddress,Type:nextHopType}' -o json
echo '=== DATA UDR ==='
az network route-table route show -g "$RG" --route-table-name rt-data -n ToAppViaNva --query '{Prefix:addressPrefix,NextHop:nextHopIpAddress,Type:nextHopType}' -o json
echo '=== SUBNET ASSOCIATIONS ==='
for pair in 'vnet-app snet-app' 'vnet-data snet-data'; do read -r VNET SUBNET <<< "$pair"; az network vnet subnet show -g "$RG" --vnet-name "$VNET" -n "$SUBNET" --query '{Name:name,RouteTable:routeTable.id}' -o json; done
echo '=== DATA NSG ==='
az network nsg rule list -g "$RG" --nsg-name nsg-data --query '[].{Name:name,Priority:priority,Access:access,Port:destinationPortRange}' -o table
echo '=== DATA DNS ==='
az network private-dns record-set a show -g "$RG" -z lab.internal -n data --query '{TTL:ttl,Records:aRecords}' -o json
echo '=== VM STATES ==='
az vm list -g "$RG" -d --query '[].{Name:name,State:powerState}' -o table
printf '\nFor active packet-path tests, start the three VMs and run Day 14 CLI tests (incurs compute charges).\n'
