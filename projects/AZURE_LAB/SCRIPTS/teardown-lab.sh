#!/usr/bin/env bash
set -euo pipefail
if [[ "${1:-}" != '--delete-core' ]]; then
  echo 'DRY RUN ONLY. To delete core lab resources, use: ./teardown-lab.sh --delete-core'
  echo 'First export evidence, inspect resource group, review locks and confirm subscription.'
  az account show --query '{Name:name,SubscriptionId:id}' -o table
  az resource list -g rg-azlab-core --query '[].{Name:name,Type:type}' -o table
  exit 0
fi
az account show --query '{Name:name,SubscriptionId:id}' -o table
az resource list -g rg-azlab-core --query '[].{Name:name,Type:type}' -o table
az lock list -g rg-azlab-core -o table
printf '\nWARNING: Deleting rg-azlab-core permanently removes the core project, including data.\n'
printf 'This does not remove rg-azlab-vpn or NetworkWatcherRG.\n'
read -r -p 'Type DELETE rg-azlab-core PERMANENTLY: ' CONFIRM
[[ "$CONFIRM" == 'DELETE rg-azlab-core PERMANENTLY' ]] || { echo 'Canceled'; exit 1; }
az group delete -n rg-azlab-core --yes
printf 'Remaining? '
az group exists -n rg-azlab-core
printf 'Review rg-azlab-vpn separately and check Cost Management after reporting delay.\n'
