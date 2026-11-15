#!/usr/bin/env bash
set -euo pipefail
: "${RG:=rg-azlab-core}"
command -v az >/dev/null || { echo "Azure CLI is required" >&2; exit 1; }
echo '=== SELECTED SUBSCRIPTION ==='
az account show --query '{Name:name,SubscriptionId:id}' -o table
echo "=== RESOURCE GROUP $RG ==="
az group show -n "$RG" --query '{Name:name,Location:location,State:properties.provisioningState}' -o table
