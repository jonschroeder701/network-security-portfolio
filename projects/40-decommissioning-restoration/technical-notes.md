# P40 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Recurring operations; reversals preserved. Twenty-three tagged records include decommission and corrective restoration work. Separate requests restored four servers and eight UAT application servers; these are reversals, not new deployments.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P40 — Decommissioning, dependency cleanup and controlled restoration

The existing user checklist provides the operational method: inspect ARP; search both Panorama estates, all five FortiManager instances and F5; remove SolarWinds nodes; remove Infoblox DNS/IPAM entries after firewall cleanup; and shut down the switch port for physical devices. The new change history supplies separate request dates, assigned tasks and scopes for this recurring responsibility.

Records include eight UAT application servers, four UAT SQL servers, individual production SQL decommissions, nine listed endpoints, four retired Cisco routers, old regional Barracuda firewalls and four superseded data-center Internet/VPN firewalls. Counts describe each source request and may overlap; they do not establish a unique lifetime total of retired physical devices. Hostname-like model abbreviations do not prove exact hardware models.

Two later changes reversed earlier decommission work because systems were still needed: four servers in one case and eight UAT application servers in another. The latter restored shared address objects/group membership across two Panorama environments. Preserve this correction and lifecycle coordination rather than claiming an uninterrupted successful retirement. In a separate physical-server isolation plan, the server remained powered for reversible recovery after switch-port shutdown; physical removal was future work.

Legacy firewall retirement included switch isolation, power-down, unracking and, in one request, wipe/recycle steps. These planned steps do not establish certified media sanitization or receipt by a recycler. Removing already-migrated or retired devices/templates from Panorama is management cleanup rather than proof of a fresh physical migration.


---

### AU21 Server decommissioning across platforms

The established workflow checks ARP, two Panorama environments, five FortiManager environments, F5 dependencies, SolarWinds nodes and Infoblox DNS/IPAM, then shuts the switch port for a physical device. Firewall references are removed before clearing DNS/IPAM. Additional VM decommissions are explicitly reported successful.

This is workflow/platform scope, not a count of retired servers. The unresolved fourth IPAM entry in training remains unresolved in that session and does not negate later successful decommissions.
