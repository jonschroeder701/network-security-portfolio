# Operations and verification scripts

All scripts assume **Azure CLI** is installed and signed into the **intended personal lab subscription**. They check or ask for explicit subscription confirmation. Run from Bash, not PowerShell. The environment is not created by these scripts.

| Script | Effect |
| --- | --- |
| `check-context.sh` | Read-only subscription and resource-group sanity checks |
| `verify-core.sh` | Read-only UDR, subnet, DNS and policy configuration; optional running-VM tests described in script |
| `start-core.sh` | Starts the **three explicitly named** core VMs after confirmation |
| `stop-core.sh` | Deallocates the same three VMs after confirmation |
| `inventory-cost.sh` | Read-only inventory of VMs, disks, IPs, gateways, firewalls and endpoints |
| `readblob-managed-identity.sh` | Runs **inside vm-app**, not Cloud Shell; performs private Blob read without logging token |
| `teardown-lab.sh` | Destructive only with explicit phrase and flags; manual resource inspection mandatory |

**Do not** run start scripts during an expensive VPN/Firewall deployment. Backup evidence before any deletion. Other than the isolated `iac/network.bicep`, full Azure resource deployment remains manual and is described in the original private workbook.
