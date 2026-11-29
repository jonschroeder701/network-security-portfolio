# P23 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Two lab contexts completed. Two lab contexts are directly confirmed. Later reports include installed gear, resolved routing/upstream blocks and an endpoint-configuration correction.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P23 FortiGate-managed FortiSwitch lab setup and installation

The user personally configured and installed FortiSwitches alongside FortiGates in two lab contexts, applying the supplied training. The work supplied switching/firewall connectivity for application and equipment testing and involved lab stakeholders, equipment preparation and field services. There is no reliable total switch count or universal model assignment.

The guided session shows locating the switch in the FortiGate managed-switch interface, authorization, checking online/synchronization state and examining port/native/allowed-VLAN information and the FortiLink relationship. Near 12:16, the user refers to the FortiSwitch as set up. The user asked whether per-port changes were needed, requested reference configurations and compared the access-switch role with Cisco and other lab arrangements.

A colleague later demonstrated standalone switch GUI/CLI and physical-port management. That is training exposure, not proof that the user separately deployed every standalone/ASA alternative discussed. Keep the directly confirmed managed-switch builds distinct from observed alternatives.

The user identified missing equipment in a lab request, including an access/bank switch and application server, and coordinated the needed preparation. A completion deadline was a requirement, not a measured turnaround achievement. The archive later reports successful installation of the lab network gear and collaborative resolution of AWS routing and upstream core-firewall blocks. Another equipment connectivity problem was traced to the endpoint's own network configuration.

These two lab contexts extend the existing application-lab and SonicWall-to-FortiGate records. They must not automatically be counted as two additional firewall migration sites or refresh sites. Later direct conversation also confirms resolving the FortiSwitch VLAN-segment warning encountered while working with a directly connected FortiGate.

## October 21 hardware, software and date additions

### VD018 — Training-lab switch and firewall diagram models

**Recorded detail:** FortiSwitch 108E; FortiGate 40F; drawing label 40FWF

**Date/context:** Diagram source; precise implementation date not supplied in the drawing labels

Direct diagram labels. The 40FWF label is retained as a source label and is not invented as a vendor part number. Separate FortiWiFi 40F/FortiOS 7.2.8 build 1639 evidence remains in the main inventory.

**Sources:** D0232, D0233 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

