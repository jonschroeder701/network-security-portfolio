# P03 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Completed phase; manager re-IP remains separate. The broader Palo Alto/F5 phase was reported completed and tested. F5 trust/HA and GUI authentication were restored. Panorama’s own address change and an older-environment phase remained separate pending work.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P03 — Management-address migration, local dependencies and completed later phase

The new management-IP note contains six old/new address rows for core, Internet and VPN HA roles at one data center. The source labels the older management environment. Although the user suggested it might relate to the broader later re-IP effort, this review preserves the source distinction instead of forcing the note into that project phase. The user explicitly performed a Palo Alto IP migration; the note's exact execution date and completion evidence are missing.

The note captures an identity dependency chain: domain-controller User-ID agents, core-firewall queries, Panorama redistribution and out-of-band access through FortiGate. Changing management addresses can affect those relationships as well as administrative reachability, object definitions and management routes. The six-row mapping is preparation evidence, not proof that all six migrations were complete at the time of writing.

The broader management re-IP project already includes 15 HA pairs and 30 Palo Alto/F5 members in earlier records. A later update reports the relevant Palo Alto/F5 phase completed and tested. Panorama's own address change remained pending receipt of a new address, while an older-environment phase awaited approval to proceed. Do not add the new six rows to the earlier 30-member scope as six new devices without a deduplication source.

Related F5 work includes restoring administrative authentication after correcting a FortiAuthenticator routing/static-route dependency, rebuilding trust after address changes and validating access. User-ID, RADIUS, DNS/IPAM, monitoring and centralized manager dependencies demonstrate why management re-IP required cross-system coordination rather than a single interface edit. All original and replacement addresses in the source are excluded from the public inventory.


---

### AU17 Management migration and F5 trust recovery

The archive reports management readdressing/hostname changes completed and tested, with FortiAuthenticator routing and firewall blocks corrected along the way. After readdressing, affected F5 pairs entered active/active. The user rebuilt device trust to restore HA. Later confirmation adds new trust authority, member re-addition, directed synchronization, automatic sync and traffic-group ordering as work performed.

F5 host and tenant management remained separate layers. FortiAuthenticator attributes and a static route were corrected and GUI authentication restored. Two unrelated physical ports were restored by reseating connections. Do not conflate those with the later optic incompatibility or trust repair.

## October 21 hardware, software and date additions

### VD027 — F5 BIG-IP GUI version and allocation

**Recorded detail:** 17.1.3.2, Build 0.0.32, Point Release 2; CPU Count 8; Active CPUs 4

**Date/context:** 2026-08-17 15:37 PDT shown in GUI

Visually verified screenshot shows online/standby and in-sync at that instant. It does not establish the entire upgrade sequence or a performance outcome. The build number now supplements the earlier abbreviated PR2 notation.

**Sources:** D0538 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

