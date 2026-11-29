# Bringing a container platform online at five sites

**Technical review:** [Low-level design and diagnostic decisions](engineering-notes.md) · [Configuration or evidence example](site-roles.yaml) · [Historical validation](validation.md)

Network architecture · five go-lives

I designed and deployed the network for five successful Tanzu Kubernetes Grid site go-lives. Infrastructure supplied six distinct platform roles. I turned them into VLANs, routed gateways, DHCP relay where needed and firewall policies that allowed each role to reach its dependencies.

## The engineering decision

Inbound users and platform nodes use different paths. For nodes, I used FQDN policies for changing external dependencies. For inbound traffic, a successful request through a weighted front door might exercise only one origin. I tested all four firewall ingress addresses individually.

![The diagram separates inbound application delivery from node-initiated connections. The core represents the role-specific gateways, not one flat subnet.](architecture.svg)

*The diagram separates inbound application delivery from node-initiated connections. The core represents the role-specific gateways, not one flat subnet.* This diagram reconstructs the relationship using generic labels.

## What I did

**Separate roles.** The design distinguished load-balancer management, cluster management nodes, management services, cluster VIPs, workload nodes and workload services. Each role had its own network purpose.

**Connect the platform.** I implemented VLANs and SVIs, added DHCP helpers for node segments, and built policy for registries, the cluster API, cloud services and operations tools.

**Prove ingress.** I traced traffic from weighted steering through firewall translation and the routed core to current and legacy ingress. All four public ingress addresses were tested.

[Validation notes and limits](validation.md) · [Editable diagram source](architecture.dot)
