#!/usr/bin/env bash
set -euo pipefail
RG=rg-azlab-core
"$(dirname "$0")/check-context.sh"
echo '=== VMS ==='; az vm list -g "$RG" -d --query '[].{Name:name,State:powerState,Size:hardwareProfile.vmSize}' -o table
echo '=== DISKS ==='; az disk list -g "$RG" --query '[].{Name:name,SizeGB:diskSizeGb,SKU:sku.name,State:diskState}' -o table
echo '=== PUBLIC IPS ==='; az network public-ip list -g "$RG" --query '[].{Name:name,IP:ipAddress,SKU:sku.name}' -o table
echo '=== LOAD BALANCERS ==='; az network lb list -g "$RG" --query '[].{Name:name,SKU:sku.name}' -o table
echo '=== PRIVATE ENDPOINTS ==='; az network private-endpoint list -g "$RG" --query '[].{Name:name,State:provisioningState}' -o table
echo '=== STORAGE ==='; az storage account list -g "$RG" --query '[].{Name:name,SKU:sku.name}' -o table
echo '=== DAY 9 VPN GATEWAYS ==='; az network vnet-gateway list -g rg-azlab-vpn --query '[].{Name:name,State:provisioningState}' -o table
echo '=== DAY 9 VPN CONNECTIONS ==='; az network vpn-connection list -g rg-azlab-vpn --query '[].{Name:name,Status:connectionStatus}' -o table
echo '=== RESOURCE GROUP STATUS ==='
for g in rg-azlab-core rg-azlab-fw rg-azlab-iac rg-azlab-vpn; do printf '%s: ' "$g"; az group exists -n "$g"; done
printf '\nReview actual dollars in Azure Cost Management > Cost analysis; CLI inventory does not calculate charges.\n'
