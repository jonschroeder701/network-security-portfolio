#!/usr/bin/env bash
set -euo pipefail
RG=rg-azlab-core
az account show --query '{Name:name,SubscriptionId:id}' -o table
read -r -p 'Type DEALLOCATE AZLAB CORE to deallocate three VMs: ' CONFIRM
[[ "$CONFIRM" == 'DEALLOCATE AZLAB CORE' ]] || { echo 'Canceled'; exit 1; }
for vm in vm-app vm-data vm-nva; do az vm deallocate -g "$RG" -n "$vm"; done
az vm list -g "$RG" -d --query '[].{Name:name,State:powerState}' -o table
