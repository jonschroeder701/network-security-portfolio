# Container-platform network segmentation — engineering design

[Project overview](README.md) · [Implementation and acceptance](engineering-runbook.md) · [CLI reference](operational-checks.cli.txt) · [Editable diagram](engineering-design.mmd)

**Artifact classification:** Reconstructed from the existing public project account. Diagram relationships and lab examples are not production exports, approved as-built drawings, or proof of execution. Where the source does not establish exact topology, values or results, the example is explicitly illustrative.

## Logical architecture

```mermaid
flowchart TD
USER["Approved clients"] --> STEER["DNS and origin steering"]
STEER --> FW["Regional firewall and NAT boundary"]
FW --> VIP["Cluster VIP network role"]
VIP --> INGRESS["Application ingress"]
INGRESS --> WN["Workload node network"]
WN --> WS["Workload data and services role"]
ADMIN["Authorized administration"] --> ALB["ALB management role"]
ADMIN --> MN["Management node role"]
MN --> MS["Management data and services role"]
MN --> DHCP["Approved DHCP relay targets"]
WN --> DHCP
MN --> DEP["Approved registry, identity and monitoring paths"]
WN --> DEP
FW --> DEPGATE["Policy and return-path verification"]
```

## Design and recorded scope

Five regional environments were reported on the new platform. Three captured sites showed six role SVIs up/up (18 observations); four individual origin paths were checked. These facts do not imply installation of Kubernetes/Tanzu or execution of every acceptance test.

## Synthetic segmentation matrix (one example region)

| Role | VLAN (example) | Prefix (example) | Policy intent |
| --- | --- | --- | --- |
| ALB management | 610 | 10.61.10.0/24 | Authorized management only |
| Management nodes | 620 | 10.61.20.0/24 | Approved infrastructure and relay |
| Management services | 630 | 10.61.30.0/24 | Explicit management service dependencies |
| Cluster VIPs | 640 | 10.61.40.0/24 | Approved ingress paths |
| Workload nodes | 650 | 10.61.50.0/24 | Node dependencies and relay |
| Workload services | 660 | 10.61.60.0/24 | Explicit application flows |

The example VLANs and prefixes are fictional. The service/data roles are not claimed to be Kubernetes pod/service CIDRs; CNI, overlays and cluster-internal addressing are not established.

## Engineering decisions

- Validate routing, NAT identity, steering and actual application responses as separate layers.
- Test each direct origin path before relying on weighted DNS or overall service health.
- Use approved FQDN dependencies and functional-owner verification; avoid treating registry reachability as proof of cluster installation.
- Distinguish relay statements from distinct DHCP servers. See [technical notes](technical-notes.md) for the observed 12 relay statements across six node SVIs.
