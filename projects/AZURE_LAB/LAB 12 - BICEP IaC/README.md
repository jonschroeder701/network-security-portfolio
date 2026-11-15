# Day 12 Bicep practice module

This Bicep template was transcribed from the provided lab guide. The user separately authored and deployed `~/azlab/network.bicep`; replace this file with the exact archived original if you need exact deployed-source provenance.

It creates an isolated VNet and NSG only. It is **not** a one-command recreation of the entire portfolio architecture.

## Re-run in an isolated disposable resource group

```bash
az group create -n rg-azlab-iac -l eastus2
az bicep build --file network.bicep
az deployment group validate -g rg-azlab-iac --template-file network.bicep
az deployment group what-if -g rg-azlab-iac --template-file network.bicep
az deployment group create -g rg-azlab-iac -n first-build --template-file network.bicep
az deployment group what-if -g rg-azlab-iac --template-file network.bicep --parameters workloadCidr=10.80.2.0/24
```

Don't recreate the optional lab just to produce screenshots; existing historical evidence is enough. Deleting `rg-azlab-iac` after testing should return `false` from `az group exists`.
