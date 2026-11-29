# Architecture and data paths

## Core addressing

| Layer | Azure resource | CIDR / IP | Role |
| --- | --- | --- | --- |
| Hub | `vnet-hub`, `snet-nva` | `10.10.0.0/16`, `10.10.1.0/24` | Central transit VNet |
| Hub VM | `vm-nva`, `nic-nva` | `10.10.1.4` | Linux IP forwarding; not a next-generation firewall |
| App | `vnet-app`, `snet-app` | `10.20.0.0/16`, `10.20.1.0/24` | Client network |
| App VM | `vm-app`, `nic-app` | `10.20.1.4` | HTTP client, managed identity for blob read |
| Private endpoint subnet | `snet-pe` | `10.20.2.0/24` | Endpoint NIC (`10.20.2.4`) |
| Data | `vnet-data`, `snet-data` | `10.30.0.0/16`, `10.30.1.0/24` | HTTP server network |
| Data VM | `vm-data`, `nic-data` | `10.30.1.4` | Python HTTP service `azlab-web` on TCP 8080 |

![Core architecture](../ARCHITECTURE/hub-spoke.svg)

## Relationships

1. `vnet-hub ↔ vnet-app` and `vnet-hub ↔ vnet-data` are peered in both directions, with forwarded traffic enabled for the transit design.
2. `vnet-app` and `vnet-data` have **no direct peering**. Azure VNet peering is not inherently transitive.
3. The NVA's Azure NIC has IP forwarding enabled; the guest kernel uses `net.ipv4.ip_forward=1`. Both are required for the intended model.
4. `rt-app` is associated with `snet-app`; route `ToDataViaNva` matches `10.30.0.0/16` and uses `VirtualAppliance 10.10.1.4`.
5. `rt-data` is associated with `snet-data`; route `ToAppViaNva` matches `10.20.0.0/16` and uses `VirtualAppliance 10.10.1.4`.
6. The hub NVA's subnet has no custom route table for this workload exercise.

## Packet path: HTTP request and reply

```mermaid
sequenceDiagram
    participant App as vm-app 10.20.1.4
    participant FabricA as Azure app-side UDR
    participant NVA as vm-nva 10.10.1.4
    participant Data as vm-data 10.30.1.4:8080
    App->>FabricA: TCP SYN to 10.30.1.4:8080
    FabricA->>NVA: rt-app selects VirtualAppliance
    NVA->>Data: Linux forwarding + peering
    Data->>NVA: Reply uses rt-data return UDR
    NVA->>App: Forwarded reply through peering
    Data-->>App: HTTP 200 / vm-data
```

The source IP remains the app VM's `10.20.1.4` in the intended private routing design (no NAT for this path). An effective route is evidence of the *selected Azure next hop*, whereas a packet trace is stronger evidence that a particular guest saw the packets. This distinction mattered when a short Day 13 capture produced an empty file even though the application test succeeded.

## Segmentation

`nsg-data` applies to the data workload subnet. `AllowAppWeb` priority 200 allows `10.20.1.0/24 → 10.30.1.0/24` on TCP 8080. `DenyOtherApp` priority 300 denies other new app-to-data traffic. An intentionally inserted `BreakWeb` deny at priority 150 superseded the allow until removed.

An NSG is a stateful L3/L4 policy filter. It is not equivalent to Palo Alto App-ID or TLS inspection. Network Watcher IP Flow Verify tests a modeled five-tuple; `curl` validates an actual service request.

## Private storage path

```mermaid
flowchart LR
    A[vm-app
System-assigned identity] -->|DNS query| D[Azure DNS + private zone]
    D -->|Storage FQDN resolves to 10.20.2.4| A
    A -->|HTTPS TLS / bearer token| PE[Private Endpoint
10.20.2.4]
    PE --> ST[Azure Blob Storage
Container: lab]
    A -->|IMDS request 169.254.169.254| MI[Azure managed identity]
    MI --> A
    ST -->|Storage Blob Data Reader enforced| A
```

The app uses the ordinary `*.blob.core.windows.net` hostname. Private DNS returns the endpoint IP. Blob data access is separately authorized by Entra ID RBAC; private reachability alone does not grant permission.

## Temporary extensions

- **Day 8:** a separately deployed Azure Firewall and a temporary firewall VNet `10.40.0.0/16`; route-table next hops temporarily pointed to the firewall, then were restored to `10.10.1.4`.
- **Day 9:** `vnet-left 10.60.0.0/16` and `vnet-right 10.70.0.0/16`, two VPN gateways and BGP neighbors. The adapted topology used only `vm-left` (`10.60.1.4`); **no right-hand VM** was deployed because of quota.
- **Day 11:** temporary internal load balancer `10.30.1.10`, backend pool `be-web`, `vm-data` and `vm-web2 10.30.1.5`; deleted after test.
- **Day 12:** isolated `10.80.0.0/16` Bicep-created VNet and NSG, created in `rg-azlab-iac`, then deleted.

See [design decisions](security-and-limitations.md) for why these optional modules were not retained in the final core deployment.
