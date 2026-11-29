#!/usr/bin/env bash
set -euo pipefail
RG=rg-azlab-core
az account show --query '{Name:name,SubscriptionId:id}' -o table
read -r -p 'Type START AZLAB CORE to start three billable VMs: ' CONFIRM
[[ "$CONFIRM" == 'START AZLAB CORE' ]] || { echo 'Canceled'; exit 1; }
for vm in vm-nva vm-app vm-data; do az vm start -g "$RG" -n "$vm"; done
az vm list -g "$RG" -d --query '[].{Name:name,State:powerState}' -o table
