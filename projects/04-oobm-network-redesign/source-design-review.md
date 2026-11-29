# OOBM supplied-drawing review

The supplied 21-page drawing package was reviewed as planning evidence. It includes two-site HLDs, physical LLDs, Nexus vPC links, Internet-switch cabling, logical routing/gateway ownership, racks/power, migration states, cutover/rollback, procurement and retained reference diagrams. Original addresses, identifiers, rack locations and commercial details are not included here.

## Relationships preserved in the reconstruction

- Each site receives a FortiGate 201G HA pair and a Nexus N9K-C93180YC-FX3 vPC pair; existing management access remains dual-homed.
- Internet access follows existing provider/router/Internet-switch handoff roles. The internal corporate path uses the DCI rather than the Internet default.
- The FortiGate cluster becomes management-gateway owner. The OOBM Nexus core transports the dedicated routing transit at Layer 2; the other OSPF endpoints are DCI SVIs.
- Existing gateways remain numerically unchanged during the planned transfer; duplicate gateway ownership must be avoided.
- The source describes 43 VLANs plus a loopback at one site and 41 VLANs plus a loopback at the other. These are planning-scope entries, not validated deployed VLAN counts.
- An OOBM-core-to-existing-core VLAN extension is conditional in the migration drawing. It must not be silently presented as an installed link.
- Prefix export, active-route checks, adjacency MTU, route tags/metrics, transit masks and authentication require final plan confirmation. Source default timer proposals are not treated as as-built values.
- Four-link double-sided vPC relationships are depicted separately for management, DCI and conditional existing-core connectivity. Exact port/channel numbers remain environment-specific.
- Dual power, airflow, vendor optics and accessory spares remain distinct from strategic chassis sparing.

## Migration evidence versus target behavior

The source shows before/during/after gateway ownership and a one-site-at-a-time approach. Readiness, traffic testing, management recovery and rollback timing are requirements. The October 14 status reports completed HLD, approximately half-complete LLD and submitted procurement requests. This review does not establish hardware receipt, installation or cutover.
