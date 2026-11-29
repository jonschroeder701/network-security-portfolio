# P30 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Requirements / investigation; acceptance missing. Design and collaborative path analysis are supported. A final redesigned production architecture and a separate origin-dependent RDP incident lack closure.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P30 — Remote-access architecture, site routing and constrained addressing

### Problem, role and environment

The user supplied configuration/architecture notes for remote access into a site environment. The notes cover two sites, core and top-of-rack stacks, management and production endpoint reachability, and a portal/gatekeeper access model. Archive context describes initial work in late 2024 that remained unfinished, followed by a requested architecture restart. The user gathered requirements, reviewed configurations, involved security and systems colleagues, supplied network details and followed up on approval/access dependencies.

The goal was controlled remote administration of application and infrastructure endpoints in an environment with limited address space, legacy attachment patterns and operational requirements for physical recovery. This includes reaching application targets, host management and lights-out management while preserving site approval and an access kill-switch mechanism. Completion of a final redesigned production architecture is not established.

### Configuration observations

The source shows Layer 3 SVIs and ACLs on the core, with Layer 2 access functions on top-of-rack switching. One additional SVI was administratively shut down. Dedicated remote-access, production VM, infrastructure-management, network-management and equipment segments appear in the requirements/configuration context. Some VMs had dual network interfaces while others did not, creating different access assumptions.

Several access interfaces retain an allowed-trunk-VLAN list in their configuration, but their operative `switchport mode access` makes them access ports. The presence of residual trunk-related lines must not be used to describe them as active trunks. This is a useful example of reading effective interface mode rather than keyword-matching a configuration.

The access model separates the user-facing portal, a gatekeeper/control component and the final application target. Logical proxy/access addresses are not necessarily the target host's actual address. NAT and possible hairpin behavior were considered because of addressing constraints and attachment relationships. ASA-based and dedicated-vSwitch arrangements appear as alternatives, not a list of all implemented solutions.

### Collaboration, design decisions and outcome

The user worked with security and systems stakeholders to clarify the permitted traffic and remote-access model. Field services were needed to verify physical connections. Site approval, kill-switch operation, infrastructure recovery access and endpoint ownership were dependencies in the design, rather than details that could be solved only by adding firewall rules. The archive retains unresolved approval/access steps; final production acceptance is not recorded.

A separate recent RDP incident also illustrates multi-origin path comparison: access worked from one origin but not another; WAN policy showed an allow without return traffic; the top-of-rack switch had no relevant ACL; host firewall was off; the kill switch was checked; and a systems engineer was attempting packet capture. This later incident was still open in the supplied update and should not be treated as closure of the earlier architecture work.

Public portfolio material for this case is a conceptual access/control diagram and requirements matrix. It does not reproduce proprietary portal endpoints, actual site addressing or a vendor-ready NAT/ASA configuration.
