# Implementation and configuration reference

## Deployment method and context

Core resources were configured through Azure Portal and Azure CLI in **Bash Cloud Shell**. Guest operations used the Azure Linux VM Agent / Run Command rather than opening Internet-facing SSH. Cloud Shell was ephemeral; files and shell variables were re-created or downloaded after sessions.

The actual small VM SKU was **`Standard_F1alds_v7`** on the last verified inventory, rather than the original guide's example `Standard_B1s`. The subscription's observed quota constraints during the VPN extension were **four vCPUs** and **three public IPv4 resources**. The final core inventory contained three VMs and three attached Standard SSD OS disks.

### Starting a session

```bash
az account show --query '{Name:name,Subscription:id}' -o table
export RG=rg-azlab-core
export LOC=eastus2
az vm list -g "$RG" -d --query '[].{Name:name,State:powerState}' -o table
```

**Account safety:** Set the subscription explicitly using your own private configuration; do not publish a hard-coded subscription GUID in the repo. [`scripts/`](../SCRIPTS/README.md) contains safer scripts that check context.

## Core resource inventory

| Resource family | Names | Final context |
| --- | --- | --- |
| VNets | `vnet-hub`, `vnet-app`, `vnet-data` | Three-region-local VNets in `eastus2` |
| Subnets | `snet-nva`, `snet-app`, `snet-pe`, `snet-data` | Workloads and Private Endpoint |
| NSGs | `nsg-hub`, `nsg-app`, `nsg-data` | Transit and workload policy |
| NICs | `nic-nva`, `nic-app`, `nic-data` | Static Azure private addresses |
| VMs | `vm-nva`, `vm-app`, `vm-data` | Ubuntu Linux, last state deallocated |
| Route tables | `rt-app`, `rt-data` | Symmetric NVA steering |
| DNS | `lab.internal`, `privatelink.blob.core.windows.net` | Private record/link resolution |
| Storage | one Standard LRS account | Private Blob service and `lab/hello.txt` |
| Private Endpoint | `pe-storage-blob` | App VNet endpoint IP `10.20.2.4` |
| Public IPs | `pip-app`, `pip-nva` | Standard static; retained at last inventory |
| Monitoring | `NetworkWatcher_eastus2` | Diagnostics; shared network watcher group |

The storage account's unique literal name is omitted from this public-facing document. See the private guide addendum or inspect the endpoint target in your own subscription.

## Useful CLI views

```bash
az network vnet peering list -g "$RG" --vnet-name vnet-app -o table
az network nic show-effective-route-table -g "$RG" -n nic-app -o table
az network nic show-effective-route-table -g "$RG" -n nic-data -o table
az network route-table route list -g "$RG" --route-table-name rt-app -o table
az network route-table route list -g "$RG" --route-table-name rt-data -o table
az network nsg rule list -g "$RG" --nsg-name nsg-data -o table
az network private-dns record-set a show -g "$RG" -z lab.internal -n data -o json
```

Effective-route diagnostics may need the VM to be allocated and running. Do not misinterpret a missing result on a deallocated VM as failed Azure routing.

## Runtime HTTP service

The data VM has a systemd service named `azlab-web` running `python3 -m http.server 8080` bound to `0.0.0.0`. Expected content is the host name, `vm-data`. The service is not a production-grade HTTP server.

```bash
az vm run-command invoke -g "$RG" -n vm-data   --command-id RunShellScript   --scripts 'systemctl is-active azlab-web; ss -lntp | grep 8080'   --query 'value[].message' -o tsv
```

## Final core state, recorded after Day 13

- `ToDataViaNva` = `10.30.0.0/16 → 10.10.1.4`.
- `ToAppViaNva` = `10.20.0.0/16 → 10.10.1.4`.
- `snet-app` bound to `rt-app`; `snet-data` bound to `rt-data`.
- `data.lab.internal` A record = `10.30.1.4`, TTL 30.
- `AllowAppWeb` 200 and `DenyOtherApp` 300; temporary `BreakWeb` absent.
- `curl http://data.lab.internal:8080/` returned `vm-data`.
- Managed identity fetched private Blob `hello.txt` with HTTP 200.
- All core VMs showed `VM deallocated`.

For reproducible testing, use [validation](validation.md), not these configuration values alone.
