# P42 — Planning detail and decision record

## Supplied-source chronology

The October 20 user statement starts a new all-Nexus routing/switching upgrade initiative with source 10.3.6 and target 10.5.6. A supplied implementation plan dated October 20 describes qualification, baseline collection, site waves, acceptance and rollback. Its timing allowances, proposed site order and observation periods are recommendations, not completed measurements.

## Work packages

| Work package | Required inputs | Decision or output | Current evidence |
|---|---|---|---|
| Estate discovery | Exact PIDs, roles, modules, images, SMUs, feature inventory | Device groups with shared qualification characteristics | Planned; full inventory not recovered |
| Upgrade-path qualification | Vendor matrix and exact source/target | Direct ISSU, intermediate hop, disruptive exception or unsupported platform | Not yet established per device |
| Forwarding readiness | vPC/peer-link/keepalive, routing, alternate capacity, orphan ports | Surviving path and owner acceptance | Planned checks |
| Pilot | One representative qualified pair per relevant group | Measured execution and application behavior | Not executed in supplied evidence |
| Waves | Accepted pilot, recovery reserve, change windows | Serialized upgrade with validation between peers | Planned |
| Closeout | Runtime versions, install logs, probes and actual dates | Updated inventory and exception register | Not yet recorded |

## Recovery design

Configuration restoration and software recovery are different procedures. Preserve the original configuration and image, stop before committing to an unqualified method, keep the healthy peer/site serving traffic, and qualify any return release path. A generic checkpoint is not evidence of a tested software downgrade. Keep firmware/BIOS/EPLD disposition explicit and avoid introducing new features until the recovery window is closed.

## Version and model boundaries

The supplied plan discusses Nexus 9000 model families and possible exceptions. Those references are qualification topics, not evidence that every family is deployed. No direct-hop support is asserted in this repository. The approved device-specific change must contain current vendor guidance and the actual installer impact output.

## October 21 hardware, software and date additions

### VD007 — Cisco Nexus Internet-layer configuration references

**Recorded detail:** NX-OS 10.3(6); BIOS 05.46

**Date/context:** 2026-09-01 device snapshots; last configuration changes 2026-08-27

Four supplied configurations explicitly pair the NX-OS and BIOS values. No hardware PID is inferred from a role-based hostname.

**Sources:** D0484, D0485, D0486, D0487 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD008 — Cisco Nexus DCI configuration references

**Recorded detail:** NX-OS 10.3(6); BIOS 01.09

**Date/context:** 2026-09-03 snapshots; last changes 2026-08-31 or 2026-09-03

Four DCI source configurations preserve software and BIOS as distinct observations.

**Sources:** D0489, D0491, D0494, D0495 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD009 — Cisco Nexus existing management/core references

**Recorded detail:** NX-OS 10.3(6); BIOS 01.09

**Date/context:** 2026-09-01 and 2026-09-03 snapshots

Multiple management/core configuration references share this pair. Repeated exports and commands do not establish additional devices.

**Sources:** D0496, D0497, D0501, D0502, D0504, D0505, D0506, D0507, D0509 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

