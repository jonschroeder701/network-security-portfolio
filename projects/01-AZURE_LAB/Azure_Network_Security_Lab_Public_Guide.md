# Azure Network Security Lab — My 14-Day Implementation Guide

**Project:** Azure networking, network security, hybrid connectivity and operational troubleshooting  
**Environment:** Personal Azure learning subscription · East US 2 · Ubuntu Linux · Azure CLI/Bash  
**Project status:** Core implementation and troubleshooting validation completed; cost-controlled temporary services removed. Final core environment was retained in a deallocated state for demonstration.  
**Audience:** Network engineers, security engineers and reviewers interested in reproducible Azure networking experiments.

> **Publication note.** This is my account of a personal hands-on lab. I removed unique Azure account identifiers, public addresses, principal IDs, temporary passwords and credential-bearing data. Resource names and RFC 1918 private addresses are retained to explain the design. Example commands are illustrative: I execute them only in a subscription I own, review the target resource group first and account for Azure CLI/version changes.

## Why I built this lab

I built this environment to connect my enterprise network/security background to Azure-native routing, security controls, identity and hybrid connectivity. My main objective was not just deploying resources; it was proving an intended packet path, introducing controlled faults, distinguishing network problems from application and authorization failures, and restoring known-good configurations.

I concentrated on a three-VNet hub-and-spoke topology, a Linux forwarding NVA, Network Security Groups (NSGs), Azure Network Watcher, private DNS, a Blob Storage Private Endpoint, and scoped managed-identity access. I also completed bounded exercises with Azure Firewall, VPN Gateway/BGP, an internal load balancer, and Bicep. I studied ExpressRoute, Virtual WAN and Palo Alto integration as architecture exercises rather than claiming to have deployed a production hybrid environment.

**Scope distinctions:** My Linux NVA is a test router, not a PAN-OS VM-Series firewall. The Bicep example automates a separate practice VNet and NSG, not my entire environment. The VPN/BGP scenario was adapted to quota limits and did not include a right-side workload VM. A control-plane status or a successful deployment does not, by itself, prove an end-to-end application flow.

## My final core architecture

![My core Azure hub-and-spoke architecture](ARCHITECTURE/hub-spoke.svg)

| Layer | Resources / configuration | Role in my lab |
| --- | --- | --- |
| Location | `eastus2`, `rg-azlab-core` | Single-region, disposable learning resources |
| Hub VNet | `vnet-hub` — `10.10.0.0/16` | Transit network; `snet-nva` `10.10.1.0/24` |
| Linux NVA | `vm-nva` / `nic-nva` — `10.10.1.4` | IP forwarding enabled in Azure and in Linux |
| App spoke | `vnet-app` — `10.20.0.0/16` | `vm-app` / `nic-app` `10.20.1.4` |
| Data spoke | `vnet-data` — `10.30.0.0/16` | `vm-data` / `nic-data` `10.30.1.4` |
| Private Endpoint subnet | `snet-pe` — `10.20.2.0/24` | Blob Private Endpoint `10.20.2.4` |
| App route table | `rt-app` | `10.30.0.0/16` → `VirtualAppliance 10.10.1.4` |
| Data route table | `rt-data` | `10.20.0.0/16` → `VirtualAppliance 10.10.1.4` |
| NSG | `nsg-data` | `AllowAppWeb` at 200; `DenyOtherApp` at 300 |
| Private DNS | `lab.internal` | `data.lab.internal` → `10.30.1.4`, TTL 30 seconds |
| Storage Private Link | `pe-storage-blob` | Normal Blob hostname resolves to private `10.20.2.4` |
| Identity | System-assigned identity on `vm-app` | `Storage Blob Data Reader` scoped to the test container |
| Compute | Three Ubuntu VMs, `Standard_F1alds_v7` | Small instances selected under available regional quota |
| Final allocation | All three core VMs `VM deallocated` | Compute halted; retained disks and networking remain billable |

The app and data spokes were both peered bidirectionally with the hub, with forwarded traffic permitted. I intentionally did **not** create direct app-to-data peering. The two workload subnets have symmetric UDRs through the NVA so that the transit experiment has an explicit forward and return path.

## How I collected and interpreted evidence

My troubleshooting baseline was always the same: **name resolution → selected forward/return routes → effective security policy → guest listener → application response → identity authorization → logs/capture → repair and retest**. For an incident, I recorded the source, destination, resolved address, protocol, port, expected behavior, observed error, UTC timestamp, specific fault, rollback, and a production detection idea. Screenshots alone do not replace an actual test result, and an Azure `Succeeded` provisioning status does not prove a data-plane flow.

---

# Day 1 — Subscription, budget, Cloud Shell and guardrails

## What I implemented

I used a personal Azure subscription and Bash in Azure Cloud Shell, selected East US 2, checked provider registrations, established a dedicated resource group, and monitored costs. I kept the cloud deployment separate from employer resources. I used small VM sizes, limited the runtime of expensive optional services, and deallocated VMs between sessions. I also learned that cost budgets generate alerts rather than enforcing a hard spending cap.

My actual subscription identifier is deliberately absent from this public version. The bootstrap pattern I used was:

```bash
# Bash in Azure Cloud Shell; substitute my subscription ID locally.
export LAB_SUB="<SUBSCRIPTION_ID>"
export RG="rg-azlab-core"
export LOC="eastus2"
export LAB_SIZE="Standard_F1alds_v7"

az account set --subscription "$LAB_SUB"
az account show --query '{Name:name,Subscription:id}' -o table
mkdir -p ~/azlab/evidence

for provider in Microsoft.Network Microsoft.Compute Microsoft.Storage \
  Microsoft.Insights Microsoft.OperationalInsights Microsoft.ManagedIdentity; do
  az provider register --namespace "$provider" --wait
done

az group create -n "$RG" -l "$LOC" --tags purpose=personal-network-lab
az vm list-usage --location "$LOC" -o table
```

**My cost-control decisions:** I reviewed Cost Management and the pricing calculator before paid gateway and firewall work. I did not use budget notifications as evidence that charges stopped. I accounted separately for VM compute, Standard SSD managed disks, static public IPs, Private Endpoint hours, VPN Gateway/Firewall runtime, data processing, and logs. I saved the Azure CLI context and deployment inventory before changing high-cost resources.

**Validation:** Account scope and region were correct; resource group and providers were available. I documented the regional vCPU/public-IP constraints that later shaped the VPN exercise.

# Day 2 — Build the network and three Linux VMs

## What I implemented

I created one hub and two workload VNets with nonoverlapping private address spaces, attached an NSG to each workload subnet, added a dedicated Private Endpoint subnet, and provisioned three Ubuntu VMs. I used a static private address at each Azure NIC rather than manually configuring a static IP inside the Linux guest. The final deployed VM SKU was `Standard_F1alds_v7`, replacing the initial sample `Standard_B1s` plan.

```bash
az network vnet create -g "$RG" -l "$LOC" -n vnet-hub \
  --address-prefixes 10.10.0.0/16 --subnet-name snet-nva \
  --subnet-prefixes 10.10.1.0/24
az network vnet create -g "$RG" -l "$LOC" -n vnet-app \
  --address-prefixes 10.20.0.0/16 --subnet-name snet-app \
  --subnet-prefixes 10.20.1.0/24
az network vnet create -g "$RG" -l "$LOC" -n vnet-data \
  --address-prefixes 10.30.0.0/16 --subnet-name snet-data \
  --subnet-prefixes 10.30.1.0/24
az network vnet subnet create -g "$RG" --vnet-name vnet-app -n snet-pe \
  --address-prefixes 10.20.2.0/24 --default-outbound-access false

for part in hub app data; do
  az network nsg create -g "$RG" -l "$LOC" -n "nsg-$part"
done
az network vnet subnet update -g "$RG" --vnet-name vnet-hub -n snet-nva --network-security-group nsg-hub
az network vnet subnet update -g "$RG" --vnet-name vnet-app -n snet-app --network-security-group nsg-app
az network vnet subnet update -g "$RG" --vnet-name vnet-data -n snet-data --network-security-group nsg-data
```

I allocated three NICs with private IPs `10.10.1.4`, `10.20.1.4`, and `10.30.1.4`, and created the VMs with system-assigned managed identities. My actual final public IP inventory had `pip-app` and `pip-nva`. I did not open inbound Internet SSH in the NSGs; I used Azure Run Command for routine guest operations.

```bash
az vm list -g "$RG" -d \
  --query '[].{Name:name,State:powerState,PrivateIP:privateIps,Size:hardwareProfile.vmSize}' -o table
az vm run-command invoke -g "$RG" -n vm-app \
  --command-id RunShellScript \
  --scripts 'hostname; ip -br addr; ip route; python3 --version' \
  --query 'value[].message' -o tsv
```

I installed essential tools (`curl`, `dnsutils`, `tcpdump`) on the lab instances and used `systemctl`, `ip route` and Azure VM/NIC inventory to distinguish guest state from Azure fabric configuration. SSH keys stayed outside the public repository.

**Validation:** The VMs had the planned private IPs and the VM agent could run commands. I established a reliable start/deallocate procedure, because stopping Linux from inside the VM is not sufficient to prove Azure compute billing has stopped.

# Day 3 — Peering and non-transitive connectivity

## What I implemented

I deployed a small Python HTTP server on TCP 8080 under a `systemd` service named `azlab-web`, then tested connectivity before and after creating VNet peerings. I configured both sides of hub-to-app and hub-to-data peering and enabled forwarded traffic on the peerings to prepare for NVA transit. I left app-to-data peering absent.

```bash
# I used one service pattern on each lab VM.
sudo mkdir -p /opt/azlab-web
hostname | sudo tee /opt/azlab-web/index.html
# The service uses python3 -m http.server 8080, User=nobody,
# WorkingDirectory=/opt/azlab-web and Restart=on-failure.

HUB_ID=$(az network vnet show -g "$RG" -n vnet-hub --query id -o tsv)
APP_ID=$(az network vnet show -g "$RG" -n vnet-app --query id -o tsv)
DATA_ID=$(az network vnet show -g "$RG" -n vnet-data --query id -o tsv)

az network vnet peering create -g "$RG" --vnet-name vnet-hub \
  -n hub-to-app --remote-vnet "$APP_ID" --allow-vnet-access --allow-forwarded-traffic
az network vnet peering create -g "$RG" --vnet-name vnet-app \
  -n app-to-hub --remote-vnet "$HUB_ID" --allow-vnet-access --allow-forwarded-traffic
az network vnet peering create -g "$RG" --vnet-name vnet-hub \
  -n hub-to-data --remote-vnet "$DATA_ID" --allow-vnet-access --allow-forwarded-traffic
az network vnet peering create -g "$RG" --vnet-name vnet-data \
  -n data-to-hub --remote-vnet "$HUB_ID" --allow-vnet-access --allow-forwarded-traffic
```

**Validation:** Hub-to-app and hub-to-data connectivity worked after peering. App-to-data communication was not automatically transitive through the hub. I used effective routes to show why routing needed to be added separately. An `Connected` peering state alone was not a substitute for a traffic test.

# Day 4 — UDRs and a Linux forwarding NVA

## What I implemented

I configured the hub Linux VM as a forwarding device by enabling IP forwarding in **two separate places**: on the Azure NIC (`enableIpForwarding`) and in the Linux kernel (`net.ipv4.ip_forward=1`). I associated `rt-app` with `snet-app` and `rt-data` with `snet-data`. Both point at the NVA's private IP `10.10.1.4` for the other spoke's VNet prefix.

```bash
az network nic update -g "$RG" -n nic-nva --ip-forwarding true
az vm run-command invoke -g "$RG" -n vm-nva \
  --command-id RunShellScript \
  --scripts 'echo net.ipv4.ip_forward=1 > /etc/sysctl.d/99-azlab-forward.conf; sysctl -p /etc/sysctl.d/99-azlab-forward.conf' \
  --query 'value[].message' -o tsv

az network route-table create -g "$RG" -l "$LOC" -n rt-app
az network route-table create -g "$RG" -l "$LOC" -n rt-data
az network route-table route create -g "$RG" --route-table-name rt-app \
  -n ToDataViaNva --address-prefix 10.30.0.0/16 \
  --next-hop-type VirtualAppliance --next-hop-ip-address 10.10.1.4
az network route-table route create -g "$RG" --route-table-name rt-data \
  -n ToAppViaNva --address-prefix 10.20.0.0/16 \
  --next-hop-type VirtualAppliance --next-hop-ip-address 10.10.1.4
az network vnet subnet update -g "$RG" --vnet-name vnet-app -n snet-app --route-table rt-app
az network vnet subnet update -g "$RG" --vnet-name vnet-data -n snet-data --route-table rt-data
```

I confirmed route selection independently of application health:

```bash
az network nic show-effective-route-table -g "$RG" -n nic-app -o table
az network nic show-effective-route-table -g "$RG" -n nic-data -o table
az network watcher show-next-hop -g "$RG" --vm vm-app \
  --source-ip 10.20.1.4 --dest-ip 10.30.1.4 -o json
az vm run-command invoke -g "$RG" -n vm-app --command-id RunShellScript \
  --scripts 'curl --connect-timeout 3 --max-time 8 http://10.30.1.4:8080/' \
  --query 'value[].message' -o tsv
```

**Validation:** The app-to-data effective next hop was `VirtualAppliance 10.10.1.4`, and a fresh HTTP request returned `vm-data`. To isolate the forwarding layer I temporarily disabled Linux IP forwarding, observed the application impact, restored forwarding and retested. I used packet capture exercises to correlate the intended path with guest traffic, and treated an initially empty capture as a capture-timing question rather than proof of path bypass.

# Day 5 — NSG segmentation and Network Watcher

## What I implemented

I limited app-to-data traffic to TCP 8080 and denied other newly initiated traffic from the app subnet to the data subnet. The `nsg-data` policy uses `AllowAppWeb` at priority 200 and `DenyOtherApp` at 300. Lower numerical priority is processed first. I verified a permitted web flow and a denied SSH-sized test flow through IP Flow Verify.

```bash
az network nsg rule create -g "$RG" --nsg-name nsg-data -n AllowAppWeb \
  --priority 200 --direction Inbound --access Allow --protocol Tcp \
  --source-address-prefixes 10.20.1.0/24 --source-port-ranges '*' \
  --destination-address-prefixes 10.30.1.0/24 --destination-port-ranges 8080
az network nsg rule create -g "$RG" --nsg-name nsg-data -n DenyOtherApp \
  --priority 300 --direction Inbound --access Deny --protocol '*' \
  --source-address-prefixes 10.20.1.0/24 --source-port-ranges '*' \
  --destination-address-prefixes 10.30.1.0/24 --destination-port-ranges '*'

az network watcher test-ip-flow -g "$RG" --vm vm-data \
  --direction Inbound --protocol TCP --local 10.30.1.4:8080 \
  --remote 10.20.1.4:50000 -o json
az network watcher test-ip-flow -g "$RG" --vm vm-data \
  --direction Inbound --protocol TCP --local 10.30.1.4:22 \
  --remote 10.20.1.4:50000 -o json
```

I also introduced a temporary rule called `BreakWeb` at priority 150 with action Deny for TCP 8080. I checked the matching rule using IP Flow Verify, initiated a fresh HTTP connection, deleted the temporary rule, and verified recovery. Existing stateful connections can behave differently from new connections after a policy change, so I explicitly retested with a new flow.

**Validation:** Port 8080 permitted, port 22 denied in the intended source/destination relationship; `BreakWeb` absent from the final policy. This exercise distinguished policy evaluation from application listener state.

# Day 6 — Private DNS and hybrid name-resolution design

## What I implemented

I created the private zone `lab.internal` with explicit A records and linked it to the VNets. I checked the resolution behavior before all links existed, then linked the remaining VNets and retested. I configured a short TTL to make wrong-record and recovery tests practical.

```bash
az network private-dns zone create -g "$RG" -n lab.internal
az network private-dns record-set a create -g "$RG" -z lab.internal -n app --ttl 30
az network private-dns record-set a add-record -g "$RG" -z lab.internal -n app -a 10.20.1.4
az network private-dns record-set a create -g "$RG" -z lab.internal -n data --ttl 30
az network private-dns record-set a add-record -g "$RG" -z lab.internal -n data -a 10.30.1.4

for part in app hub data; do
  VNET_ID=$(az network vnet show -g "$RG" -n "vnet-$part" --query id -o tsv)
  az network private-dns link vnet create -g "$RG" -z lab.internal \
    -n "link-$part" --virtual-network "$VNET_ID" --registration-enabled false
done
```

I deliberately changed `data.lab.internal` from `10.30.1.4` to unused `10.30.1.99` and compared hostname-based HTTP with a direct-IP HTTP request. The direct IP continuing to work isolated DNS from the network path. I restored the A record and accounted for resolver caching before final verification.

```bash
az network private-dns record-set a show -g "$RG" -z lab.internal -n data \
  --query '{TTL:ttl,Addresses:aRecords}' -o json
az vm run-command invoke -g "$RG" -n vm-app --command-id RunShellScript \
  --scripts 'resolvectl flush-caches || true; dig +short data.lab.internal; curl --max-time 8 http://data.lab.internal:8080/' \
  --query 'value[].message' -o tsv
```

**Validation:** Final record `data.lab.internal = 10.30.1.4`, TTL 30 seconds, followed by a successful `vm-data` response. I also documented the conceptual hybrid DNS design: a DNS Private Resolver inbound endpoint and conditional forwarder can connect on-premises resolvers to Azure Private DNS; deploying the managed resolver was not necessary for this project.

# Day 7 — Private Blob Storage, Private Endpoint and managed identity

## What I implemented

I created a Standard LRS Blob Storage account with anonymous access and shared-key authentication disabled. I uploaded a harmless test object to container `lab`, added a Blob Private Endpoint to `snet-pe`, linked the `privatelink.blob.core.windows.net` private zone, and disabled public network access after initial provisioning. The endpoint private IP was `10.20.2.4`.

I gave the system-assigned managed identity on `vm-app` **Storage Blob Data Reader** at the test-container scope rather than broad account or subscription permissions. My application continued requesting the normal HTTPS Blob hostname, preserving TLS hostname verification. I obtained an Azure Storage token inside the VM from its instance metadata endpoint and used the token only in the authenticated HTTPS request, without printing it.

```bash
# I resolve the real storage account in my private subscription; no unique name is committed.
ST_ID=$(az network private-endpoint show -g "$RG" -n pe-storage-blob \
  --query 'privateLinkServiceConnections[0].privateLinkServiceId' -o tsv)
ST="${ST_ID##*/}"
APP_PRINCIPAL=$(az vm show -g "$RG" -n vm-app --query identity.principalId -o tsv)
CONTAINER_SCOPE="$ST_ID/blobServices/default/containers/lab"

az network private-endpoint show -g "$RG" -n pe-storage-blob \
  --query '{State:provisioningState,Status:privateLinkServiceConnections[0].privateLinkServiceConnectionState.status}' -o json
az storage account show -g "$RG" -n "$ST" \
  --query '{PublicNetwork:publicNetworkAccess,SharedKey:allowSharedKeyAccess}' -o json
az role assignment list --assignee "$APP_PRINCIPAL" \
  --scope "$CONTAINER_SCOPE" --include-inherited \
  --query '[].{Role:roleDefinitionName,Scope:scope}' -o table
```

To verify the data-plane read, I ran a Python script on `vm-app` that queried IMDS at `169.254.169.254` for a token scoped to `https://storage.azure.com/`, then requested `https://<STORAGE_ACCOUNT>.blob.core.windows.net/lab/hello.txt` with the bearer token. The account name was injected from Cloud Shell into the guest script. I corrected a shell-wrapper problem during the lab: Azure Run Command invoked `/bin/sh` for a wrapper whose first line was an `export`, so `set -euo pipefail` failed. I switched the wrapper to a POSIX-compatible `set -eu` pattern.

I then tested authorization independently of the private network. Removing the narrowly scoped reader assignment (and accounting for propagation and cached tokens) produced an authorization-denial scenario. After restoring the role, the managed-identity request succeeded.

**Final observed result:** HTTP 200 with `Azure private storage lab succeeded`. The record, endpoint connectivity, identity permissions and data read were verified separately. This is evidence that private network access and data authorization are independent controls.

---
# Day 8 — Azure Firewall policy, traffic steering and logging

## What I implemented

I extended the hub-and-spoke design with a **temporary** Azure Firewall environment in a dedicated resource group. I used a firewall VNet with `AzureFirewallSubnet`, a firewall policy, targeted network/application rules and Log Analytics diagnostics. This was a deliberately short paid-service exercise: I did not keep the firewall running outside the test window.

I first confirmed the original NVA routing and preserved its route entries for rollback. For the network-rule test, the firewall policy permitted a tightly scoped app-to-data TCP 8080 flow. I then changed the two spoke routes to the Azure Firewall private IP for inspection, initiated new application sessions, and correlated the connection with firewall logging. I separately exercised a policy-deny scenario and restored the original allow. For application rules I evaluated HTTPS FQDN filtering and the difference between transport matching and application-layer behavior.

```bash
# The exact Azure Firewall private IP was discovered dynamically at deployment time.
# The route names retained 'ViaNva' from the earlier lab despite the temporary new next hop.
FW_IP="<TEMPORARY_FIREWALL_PRIVATE_IP>"
az network route-table route update -g "$RG" \
  --route-table-name rt-app -n ToDataViaNva --next-hop-ip-address "$FW_IP"
az network route-table route update -g "$RG" \
  --route-table-name rt-data -n ToAppViaNva --next-hop-ip-address "$FW_IP"
az network watcher show-next-hop -g "$RG" --vm vm-app \
  --source-ip 10.20.1.4 --dest-ip 10.30.1.4 -o json
```

I used focused diagnostic collection instead of enabling every possible log category. In the resource-specific Log Analytics tables, the targeted query was:

```kusto
AZFWNetworkRule
| where TimeGenerated > ago(1h)
| where SourceIp == '10.20.1.4'
| project TimeGenerated, SourceIp, DestinationIp, DestinationPort, Action
| order by TimeGenerated desc
| take 20
```

**What I learned:** Azure Firewall's `Allow` action does not override an NSG deny, and an application rule is not interchangeable with a network rule. I also differentiated firewall-log ingestion delays from an actual packet-path problem. I kept the routing rollback independent from the firewall lifecycle.

**Rollback and cost control:** I restored **both** `ToDataViaNva` and `ToAppViaNva` to `10.10.1.4`, reran the core connection test, exported relevant evidence, and removed the paid firewall environment. The Day 13 inventory later confirmed `rg-azlab-fw` was absent.

# Day 9 — VNet-to-VNet VPN Gateway, BGP and route preference

## What I implemented

I created separate left and right test VNets (`10.60.0.0/16` and `10.70.0.0/16`) under `rg-azlab-vpn`, built two temporary route-based VPN gateways with BGP enabled, configured VNet-to-VNet VPN connectivity, and inspected tunnel and route/control-plane behavior.

The plan was adjusted to fit the available trial subscription quota: I had a regional limit of four vCPUs and three public IPv4 allocations. I used `vm-left` (`10.60.1.4`) for route verification. **I did not deploy a `vm-right` workload**, so I do not claim a successful HTTP application session to `10.70.1.4`. I temporarily reused eligible public IP allocations during gateway provisioning and restored core NIC associations after the VPN exercise.

## How I separated the checks

| Question | Evidence I used | What it establishes |
| --- | --- | --- |
| Is the VPN connection established? | Azure connection status | Gateway-reported tunnel state |
| Is BGP established? | Peer status | Routing control-plane adjacency |
| What prefixes were exchanged? | Learned and advertised route output | Route visibility, not application success |
| Which path would Azure select? | Effective routes and Network Watcher | Fabric route selection for a destination |
| Does the application work end to end? | HTTP from a real source to a real listener | Not established for a nonexistent right-side workload |

My key fault was a user-defined `/32` blackhole route, more specific than a broader route learned for the remote network:

```bash
# Representative Day 9 blackhole configuration.
# I created rt-vpn-test before adding the host route.
az network route-table route create -g rg-azlab-vpn \
  --route-table-name rt-vpn-test -n DropRightHost \
  --address-prefix 10.70.1.4/32 --next-hop-type None
```

A `10.70.1.4/32` route has greater prefix specificity than `10.70.0.0/16`; the selected host route can blackhole traffic even if IPsec and BGP remain healthy. I restored the original routing after the exercise.

I used commands such as these while the gateways existed:

```bash
az network vnet-gateway list-bgp-peer-status -g rg-azlab-vpn -n vng-left -o table
az network vnet-gateway list-learned-routes -g rg-azlab-vpn -n vng-left -o table
az network nic show-effective-route-table -g rg-azlab-vpn -n nic-left -o table
```

**Cleanup:** I deleted the temporary VPN gateways and connections and removed the left workload VM when finished. My later verification returned no gateways or connections. I retained only basic VNets and NSGs in the VPN resource group pending the final teardown. I preserved the VPN configuration exports separately from my public documentation and reviewed them before publishing screenshots.

# Day 10 — Hybrid networking and Palo Alto integration design

## What I designed

I mapped my core hub-and-spoke model to a more realistic enterprise hybrid network, identifying where VPN Gateway, ExpressRoute, Azure Virtual WAN, Azure Route Server, private DNS resolution, and VM-Series firewalls would fit. This was **architecture/design study**, not a claim that I deployed a production ExpressRoute circuit or Azure Virtual WAN hub.

My design considered branch/on-premises reachability, route ownership, BGP, firewall policy, symmetric forwarding, private application publishing, migration/cutover, logging, high availability, and rollback.

| Service | Why I would choose it | What it does not automatically provide |
| --- | --- | --- |
| VPN Gateway | Managed encrypted network tunnels over the Internet | Application-level access authorization |
| ExpressRoute | Carrier-backed private connectivity | Encryption by default in all configurations |
| Virtual WAN | Managed hub and multi-site routing model | An interchangeable replacement for every custom hub control |
| Azure Route Server | Dynamic route exchange with supported NVAs | Inline packet inspection |
| Azure Firewall | Managed network/application rule enforcement | Palo Alto App-ID/Threat Prevention parity |
| Palo Alto VM-Series | Existing enterprise firewall capabilities in Azure | Automatic Azure UDR updates or correct return routing |
| DNS Private Resolver | Hybrid private DNS forwarding | Authorization to a private endpoint service |

I produced a conceptual traffic flow diagram from on-premises through VPN/ExpressRoute to an Azure inspection layer and a private workload. I also documented the difference between Azure's **fabric route selection** and the firewall's own routing table. I would verify both before assuming the security device observes a session.

**Production considerations I identified:** dual-zone resilience, dedicated management access, controlled egress, resource/log budgets, infrastructure-as-code deployment, automated testing, change review, separate identities, Key Vault or equivalent secret management, and documented rollback triggers.

# Day 11 — Internal Standard Load Balancer and backend health

## What I implemented

I temporarily added a second Ubuntu web VM (`vm-web2`, `10.30.1.5`) in the data spoke and configured its TCP 8080 Python HTTP service. I deployed a **Standard Internal Load Balancer** with frontend `10.30.1.10`, backend pool `be-web`, HTTP health probe `hp-web` against `/` on port 8080, and a TCP 8080 rule. Both `vm-data` and `vm-web2` were attached to the backend pool.

I first verified each backend independently. The earliest web-server test ran before the service was ready and produced a connection error; a subsequent verification returned HTTP 200 with the expected hostname. After both backends were healthy, I tested the internal frontend from `vm-app`.

```bash
# Inspection pattern while the temporary load balancer existed.
az network lb show -g "$RG" -n lb-internal \
  --query '{Frontend:frontendIPConfigurations[].privateIPAddress,BackendPools:backendAddressPools[].name}' \
  -o json
az vm run-command invoke -g "$RG" -n vm-app \
  --command-id RunShellScript \
  --scripts 'for n in $(seq 1 30); do curl -sS --max-time 5 http://10.30.1.10:8080/; done' \
  --query 'value[].message' -o tsv
```

**Measured observation:** In one 30-request sample, 23 requests reached `vm-data` and seven reached `vm-web2`. I used that result only to show both backends received requests, not to claim uniform distribution or a particular algorithm guarantee.

I then stopped one backend's web service and tested new connections after health-probe convergence, restored the service, and retested. I distinguished backend probe status from established connections and did not equate a healthy probe with full application correctness.

**Cleanup:** I detached both backend NICs from `be-web` and deleted `lb-internal`, `vm-web2`, its NIC, Standard public IP and OS disk. A later inventory confirmed those temporary resources no longer existed. The original core `vm-data` was retained.

# Day 12 — Bicep, repeatability and governance

## What I implemented

I installed Bicep and authored a small, parameterized template for a separate practice network in `rg-azlab-iac`. It created an NSG (`practice-nsg`), a VNet (`practice-vnet`, `10.80.0.0/16`), and subnet `snet-workload`, with a rule named `AllowInternalWeb` allowing TCP 8080 from the practice VNet address range. The subnet CIDR was a parameter, initially `10.80.1.0/24`. I set `defaultOutboundAccess: false` and attached the NSG to the subnet.

The actual Bicep file is maintained separately at [`EVIDENCE/LAB%2012%20-%20BICEP%20IaC/network.bicep`](EVIDENCE/LAB%2012%20-%20BICEP%20IaC/network.bicep). This example **did not deploy** the three-VM core lab.

```bash
az bicep build --file ~/azlab/network.bicep
az deployment group validate -g rg-azlab-iac \
  --template-file ~/azlab/network.bicep
az deployment group what-if -g rg-azlab-iac \
  --template-file ~/azlab/network.bicep
az deployment group create -g rg-azlab-iac -n first-build \
  --template-file ~/azlab/network.bicep
```

I verified the resulting VNet, subnet, NSG association and security-rule properties. I then demonstrated a parameter update to `10.80.2.0/24` and used a second deployment (`subnet-change`) to apply it. A repeat `what-if` showed no substantive intended subnet/NSG difference; one provider-default field, `privateEndpointVNetPolicies`, appeared as noisy output, which I did not mistake for a new intended configuration change.

I also tested an Azure `CanNotDelete` resource lock. Deletion was blocked as expected; I removed the specific lock and completed the practice-resource cleanup. A Cloud Shell authentication timeout interrupted one check, so I later verified the final group was actually absent.

```bash
az lock create -g rg-azlab-iac -n lab-delete-lock --lock-type CanNotDelete
# Group deletion was intentionally tested and blocked by the lock.
az lock delete -g rg-azlab-iac -n lab-delete-lock
az group delete -n rg-azlab-iac --yes
az group exists -n rg-azlab-iac
```

**Final observed result:** Bicep validation and both deployments succeeded; the lock test passed, and `az group exists` returned `false` after cleanup. This is a bounded example of IaC and governance, not full infrastructure automation.

# Day 13 — Troubleshooting without guessing

## My repeatable diagnostic process

I used the same troubleshooting order across every case: resolve the destination, identify the source NIC's selected Azure route, verify the return path, evaluate the relevant five-tuple against effective NSG policy, inspect the guest listener, validate the actual application request, then test authorization and logs. I changed one condition at a time and restored the known-good setting.

| Exercise | Intentional fault or diagnostic | Evidence I used | Repair or outcome |
| ---: | --- | --- | --- |
| 1 | Wrong app UDR next hop `10.10.1.99` | Network Watcher next hop, effective routes, HTTP | Restored `10.10.1.4` |
| 2 | `rt-data` detached from `snet-data` | Subnet association, `nic-data` routes, app traffic | Reattached `rt-data` |
| 3 | Higher-priority `BreakWeb` deny at 150 | IP Flow Verify and new TCP connection | Removed `BreakWeb` |
| 4 | Wrong `data.lab.internal` A record `.99` | `dig`, TTL, name vs direct-IP HTTP | Restored `10.30.1.4` |
| 5 | Blob Data Reader permission removed | Private DNS/endpoint still correct; data authorization | Reassigned reader role; final HTTP 200 |
| 6 | `azlab-web` stopped on `vm-data` | Policy still Allow; `systemctl`, `ss`, local `curl` | Restarted service; HTTP restored |
| 7 | VM agent unreachable *diagnostic only* | Agent status, extensions, route, DNS and platform VIP | No deliberate lockout; agent healthy |
| 8 | BGP/route blackhole retrospective | Archived gateway/BGP configuration and `/32` route scenario | Explained selected-route precedence |
| 9 | No firewall/NVA session recorded initially | Both NIC routes, correct DNS, HTTP and empty PCAP | Checked capture timing/interface before conclusions |
| 10 | Overnight billing concern | Subscription resource inventory, VM allocation states, disks/IPs | Removed temporary services; deallocated VMs |

### Detailed case: next-hop misconfiguration

I changed `rt-app / ToDataViaNva` from `10.10.1.4` to unused `10.10.1.99` for destination `10.30.0.0/16`. Network Watcher identified the selected (but unusable) next hop. I restored the original IP and verified application recovery. My conclusion named the **exact originating subnet, route table, prefix and next hop** rather than merely describing a general Azure routing failure.

### Detailed case: NSG priority shadowing

I added `BreakWeb` Deny at priority 150. Since this came before `AllowAppWeb` at priority 200, another allow at 250 could not override the denial. I inspected the selected security rule with IP Flow Verify and used a fresh TCP connection. After deleting the temporary rule, TCP 8080 was again permitted.

### Detailed case: storage identity versus connectivity

I verified that the normal Blob hostname resolved to Private Endpoint `10.20.2.4`, and the Private Endpoint connection was approved. The ability to reach the private endpoint did not grant permission to read the blob. I used the VM's system-assigned identity and the container-scoped data role; the final authenticated read returned HTTP 200 and my original test content. I did not make the storage account publicly reachable to work around an authorization failure.

### Detailed case: guest service not listening

I stopped only `azlab-web` on `vm-data`, while the NSG still allowed the flow. I checked the unit's state, TCP 8080 listener, and loopback HTTP request. Restarting the service and verifying remote HTTP separated an application failure from a policy failure.

### VM agent diagnostic and capture discipline

For the Azure Linux Agent check, I did not deliberately lock myself out. My observed VM agent was active, and Azure Run Command executed. I confirmed Azure-provided DNS and probed platform VIP `168.63.129.16`. The HTTP service responded with a 400 to a generic request; I treated that only as evidence of HTTP reachability, not application-level health. IMDS at `169.254.169.254` served a different purpose: guest metadata and managed-identity tokens.

An initial NVA capture produced a 24-byte empty PCAP even while HTTP and Azure route selection were successful. I treated this as an **observability limitation** until capture timing and interfaces were checked, using a longer capture window and multiple new sessions. I do not publish invented packet counts or claim that an empty PCAP proves the firewall did not receive packets.

## My final Day 13 verification

I ended Day 13 with the following directly observed state:

```text
rt-app / ToDataViaNva = 10.30.0.0/16 → 10.10.1.4
rt-data / ToAppViaNva = 10.20.0.0/16 → 10.10.1.4
snet-app → rt-app
snet-data → rt-data
data.lab.internal = 10.30.1.4 (TTL 30)
AllowAppWeb priority 200 = Allow
DenyOtherApp priority 300 = Deny
BreakWeb = absent
curl http://data.lab.internal:8080/ = vm-data
Managed-identity blob read = HTTP 200
vm-app / vm-data / vm-nva = VM deallocated
```

My final Azure inventory contained three attached Standard SSD OS disks, two Standard public IPs, one Blob Private Endpoint and one Standard LRS storage account, but no VPN gateways, VPN connections, internal load balancer, Azure Firewall or Log Analytics workspace. The Day 12 IaC and Day 8 Firewall resource groups were absent; Day 9's group retained only its basic VNets and NSGs.

# Day 14 — Final demonstration, documentation and cost-aware retention

## What I demonstrated

I assembled the end-to-end narrative using the saved screenshots and final CLI verification: hub-and-spoke topology, no direct spoke peering, effective NVA route selection, app-to-data TCP 8080, NSG allow/deny behavior, private DNS, approved Storage Private Endpoint, disabled public network access and managed-identity blob read.

I selected three incidents to explain concisely: a wrong next hop, a higher-priority NSG deny, and a private-storage authorization failure. For each I described the intentional change, the two evidence sources that isolated the fault, the exact repair, and how I would detect the problem in production.

My two-minute explanation emphasizes actual lab work and separates it from enterprise production experience:

> I built a three-VNet Azure hub-and-spoke lab to strengthen my Azure-native networking skills. I configured bidirectional hub peerings, a Linux forwarding NVA, symmetric spoke UDRs, NSG segmentation, private DNS and a private Blob Storage endpoint. I verified the selected routes and an actual application flow, then introduced controlled routing, policy, DNS and service failures to isolate and repair them. I also practiced scoped managed identity access, temporary Azure Firewall and VPN/BGP exercises, internal load-balancer health testing, and a separate Bicep VNet/NSG deployment. The hybrid ExpressRoute and Palo Alto integration work was architecture study rather than an additional production deployment.

## End-of-lab state and teardown decision

I kept the three core VMs **deallocated** pending final demonstration and review. I did not delete `rg-azlab-core` at the end of Day 13, because I wanted the environment available for a short follow-up test. This was a conscious cost/learning tradeoff: VM compute was stopped, but retained disks, public IPs, storage and Private Endpoint services could still accrue charges.

My final teardown sequence is documented but intentionally not presented as already executed:

```bash
# Destructive: I use this only after reviewing inventory, retaining evidence,
# and confirming the subscription/resource group.
az account show --query '{Name:name,Subscription:id}' -o table
az resource list -g rg-azlab-core -o table
az lock list -g rg-azlab-core -o table
az group exists -n rg-azlab-fw
az group exists -n rg-azlab-iac
az group exists -n rg-azlab-vpn

# Only when the core environment is no longer needed:
# az group delete -n rg-azlab-core --yes
# az group exists -n rg-azlab-core
# Review the subscription for orphaned resources and cost reporting delays.
```

I will separately review `rg-azlab-vpn` before deleting its remaining basic network resources, and I will not blindly delete `NetworkWatcherRG`, which can contain shared diagnostics. After teardown I will use Cost Management to confirm actual billed meters have stopped, allowing for reporting latency.

---

# Operations reference

## Start a short demonstration session

```bash
export RG=rg-azlab-core
export LOC=eastus2
az account show --query '{Name:name,Subscription:id}' -o table
az vm list -g "$RG" -d --query '[].{Name:name,State:powerState}' -o table

for vm in vm-nva vm-data vm-app; do
  az vm start -g "$RG" -n "$vm"
done

az network watcher show-next-hop -g "$RG" --vm vm-app \
  --source-ip 10.20.1.4 --dest-ip 10.30.1.4 -o json
az vm run-command invoke -g "$RG" -n vm-app \
  --command-id RunShellScript \
  --scripts 'dig +short data.lab.internal; curl --fail --max-time 8 http://data.lab.internal:8080/' \
  --query 'value[].message' -o tsv
```

## Shut down compute allocation

```bash
for vm in vm-app vm-data vm-nva; do
  az vm deallocate -g rg-azlab-core -n "$vm"
done
az vm list -g rg-azlab-core -d \
  --query '[].{Name:name,State:powerState}' -o table
# Expected: three instances report 'VM deallocated'.
```

## Verify configuration without recreating resources

```bash
az network route-table route list -g "$RG" --route-table-name rt-app -o table
az network route-table route list -g "$RG" --route-table-name rt-data -o table
az network vnet subnet show -g "$RG" --vnet-name vnet-app -n snet-app \
  --query routeTable.id -o tsv
az network vnet subnet show -g "$RG" --vnet-name vnet-data -n snet-data \
  --query routeTable.id -o tsv
az network nsg rule list -g "$RG" --nsg-name nsg-data -o table
az network private-dns record-set a show -g "$RG" -z lab.internal -n data -o json
az network private-endpoint show -g "$RG" -n pe-storage-blob \
  --query '{Status:privateLinkServiceConnections[0].privateLinkServiceConnectionState.status}' -o json
```

## What I keep private

I retain complete Azure export JSON, personal subscription and tenant identifiers, access principal IDs, original VPN connections, authentication details, public IP addresses, SSH keys, SAS tokens, packet payloads and any credential-bearing artifacts outside the public repository. I review screenshots for visible account information before publication. A resource's descriptive name or RFC1918 IP can support architectural explanation; a secret or unique account identifier is unnecessary to reproduce the concepts.

## Limitations and production follow-up

- The lab is a single-region learning environment, not a production HA or DR implementation.
- I used a Linux NVA for forwarding, not PAN-OS inspection or Panorama-managed VM-Series deployment.
- I did not use Bicep to deploy the complete multi-day lab.
- The VPN/BGP exercise was constrained by quota and lacked a right-hand workload VM, so it did not prove end-to-end application connectivity across that tunnel.
- Some operational troubleshooting used retained configuration and diagnostic scenarios after paid services had been deleted.
- An Azure NSG is a stateful five-tuple filter, not a substitute for application-aware firewall threat inspection.
- A successful Private Endpoint route does not authorize Blob operations; identity and data permissions are separate.
- Budget notifications do not stop charges and VM deallocation does not remove disk, public IP or Private Endpoint fees.

## References

For my design and CLI research I consulted Microsoft Learn documentation on [Azure hub-and-spoke networking](https://learn.microsoft.com/en-us/azure/architecture/networking/architecture/hub-spoke), [VNet peering](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-network-peering-overview), [virtual network traffic routing](https://learn.microsoft.com/en-us/azure/virtual-network/virtual-networks-udr-overview), [Network Watcher](https://learn.microsoft.com/en-us/azure/network-watcher/network-watcher-overview), [Private Endpoint DNS](https://learn.microsoft.com/en-us/azure/private-link/private-endpoint-dns), [Azure VM managed identities](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview), [Azure VPN Gateway](https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-about-vpngateways), [Azure Firewall](https://learn.microsoft.com/en-us/azure/firewall/overview), and [Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/overview).
