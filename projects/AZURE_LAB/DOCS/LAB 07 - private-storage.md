# Private DNS, Private Endpoint and managed identity

## Purpose

Prove that a client VM can access Azure Blob Storage on a private IP while **public network access is disabled**, with authorization granted only through the VM's scoped Microsoft Entra managed identity.

## Design

- One Standard LRS storage account containing Blob container `lab` and test object `hello.txt`.
- Blob Private Endpoint `pe-storage-blob` associated with a NIC inside `vnet-app/snet-pe`.
- Endpoint private IP observed: `10.20.2.4`.
- Private DNS zone `privatelink.blob.core.windows.net`, linked to `vnet-app`.
- Client uses the **normal** `<account>.blob.core.windows.net` FQDN; DNS follows the private endpoint alias chain.
- `vm-app` uses a system-assigned managed identity with `Storage Blob Data Reader` at the container scope, rather than embedding access keys.
- Public network access to the account is disabled in the lab baseline.

## Troubleshooting layers

| Layer | How to inspect | Failure example |
| --- | --- | --- |
| Naming | `dig +short <account>.blob.core.windows.net` from `vm-app` | Hostname resolves publicly or to wrong IP |
| Endpoint | `az network private-endpoint show` | Connection not Approved |
| Network | Azure effective route, private DNS VNet link, guest HTTPS | Private IP unreachable |
| Identity | IMDS token request on guest | No managed identity/token |
| Authorization | Effective Blob Data Reader role and storage HTTP response | HTTP 403 despite working network |
| Service | Blob URL, container/object name | HTTP 404 for nonexistent object |

`169.254.169.254` is the local Azure Instance Metadata Service address used to request a managed-identity token. `168.63.129.16` is Azure's special platform address including Azure-provided DNS. They are not VNet CIDR addresses.

## Discover the account without hardcoding its name

```bash
RG=rg-azlab-core
ST_ID=$(az network private-endpoint show -g "$RG" -n pe-storage-blob   --query 'privateLinkServiceConnections[0].privateLinkServiceId' -o tsv)
ST=${ST_ID##*/}
APP_PRINCIPAL=$(az vm show -g "$RG" -n vm-app --query identity.principalId -o tsv)
CONTAINER_SCOPE="$ST_ID/blobServices/default/containers/lab"
printf 'Account: %s
' "$ST"
```

## Verification

```bash
az network private-endpoint show -g "$RG" -n pe-storage-blob   --query '{Connection:privateLinkServiceConnections[0].privateLinkServiceConnectionState.status,State:provisioningState}' -o json
az storage account show -g "$RG" -n "$ST"   --query '{PublicNetwork:publicNetworkAccess,SharedKey:allowSharedKeyAccess}' -o json
az role assignment list --assignee "$APP_PRINCIPAL" --scope "$CONTAINER_SCOPE"   --include-inherited --query '[].{Role:roleDefinitionName,Scope:scope}' -o table
```

Use [`scripts/readblob-managed-identity.sh`](../scripts/readblob-managed-identity.sh) *inside the guest*, or send it with Run Command after setting `ST_ACCOUNT`. It requests a token from IMDS without printing it and performs the HTTPS request. The recorded restored read returned **HTTP 200** and `Azure private storage lab succeeded`.

## Shell interpreter correction

During Day 13, a Run Command wrapper placed `export ST_ACCOUNT=...` before `#!/bin/bash`; the agent's shell wrapper interpreted `set -euo pipefail` under `/bin/sh` (`dash`), failing before Python executed. The corrected script uses POSIX `set -eu` and avoids requiring Bash-only semantics. **Do not interpret that shell error as a Blob permissions or Private Endpoint failure.**

## Security takeaways

Private Endpoint restricts network access; Entra RBAC restricts allowed data operations. Resource management roles such as Contributor do not automatically grant Blob data access. Keep public network access disabled, scope the data role to the smallest required container, and avoid embedding secrets or uploading raw access tokens to evidence.
