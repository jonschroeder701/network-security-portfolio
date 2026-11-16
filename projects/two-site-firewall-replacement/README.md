# Replacing two site edges and preserving cloud reachability

**Technical review:** [Low-level design and diagnostic decisions](engineering-notes.md) · [Configuration or evidence example](edge-migration.yaml) · [Historical validation](validation.md)

Firewall migration · two sites

I replaced SonicWall edges at two enterprise lab sites with FortiGate firewalls and integrated the on-premises switching and application paths. Both sites passed post-change testing. I observed less than one minute of interruption during routing convergence.

## The engineering decision

The legacy devices had different interface, DHCP, NAT and VPN arrangements. A literal rule-by-rule copy would not show whether clients could use the new default gateway or reach a cloud service through a hub. I mapped those dependencies before moving the sites.

![The two site edges connect to a logical hub layer. The drawing does not imply a particular tunnel count or physical HA mode.](architecture.svg)

*The two site edges connect to a logical hub layer. The drawing does not imply a particular tunnel count or physical HA mode.* This diagram reconstructs the relationship using generic labels.

## What I did

**Map services.** I separated local client services from routed dependencies: gateway, DHCP, DNS, application access, management and the hub path.

**Move the edge.** I integrated the new edge and switches into an ADVPN design using OSPF toward data-center hubs. My responsibility stopped at the on-premises network.

**Test through the hub.** I checked client addressing and resolution, management, applications, HA and reachability to a cloud-hosted service through the hub VPN.

[Validation notes and limits](validation.md) · [Editable diagram source](architecture.dot)
