# P29 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Investigation documented; closure missing. The September 16, 2025 notes establish systematic evidence collection. Final cause, corrective change and successful closure are not recorded.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P29 / I19 — Layer 2 path tracing through Nexus switching to ESXi

### Personal work, problem and evidence boundary

The user supplied notes from an incident they personally troubleshot. The CLI timestamps place the captured work on 16 September 2025, approximately 11:15–11:33, with no timezone given. The investigation follows two VM endpoint addresses through ARP and MAC tables, core and aggregation port channels, top-of-rack interfaces and ESXi uplinks. The supplied note ends with evidence collection; it does not identify a final root cause, corrective change or successful closure.

The method is valuable independent of an unrecorded resolution: establish the Layer 3-to-Layer 2 association, locate the MAC on each switch, follow the logical uplink, verify the VLAN and trunk membership along that path, identify the host-facing aggregate and compare the host uplink context. This supports systematic network isolation and physical/logical path mapping without pretending that every collected observation was a failure.

### Observed path and checks

The captured path is core Port-Channel 11 to aggregation Port-Channel 12, then host-facing Port-Channels 123 and 125 on top-of-rack switching and ESXi `vmnic1`. Port-channel numbers are local identifiers, not universal end-to-end labels. The public portfolio uses replacement logical names; these numeric source observations are retained here only as technical evidence of the investigation method.

The notes contain ARP-to-MAC correlation, MAC address-table inspection, interface and port-channel checks, trunk VLAN review, interface descriptions and neighbor discovery. The core/aggregation links show jumbo MTU 9,216, trunking, vPC context, 40 Gb/s aggregation links and active LACP on upstream connections. The host-facing port-channel summary shows `SU` and member `P` flags but protocol `NONE`, establishing static aggregation for those captured server links. Do not label them LACP merely because other links in the same environment use it.

The full allowed-VLAN lists differed between the core and aggregation switches, but the VLAN being investigated was present on both captured lists. Therefore the note does not establish a missing-VLAN root cause. Similarly, a link reported bundled/up is a state observation rather than proof that all traffic or host teaming behavior was correct.

### Hardware and software context

| Layer | Recorded version/model evidence | Precision and limits |
|---|---|---|
| Core switch | NX-OS 10.3(6); BIOS 05.51 | Direct command-output context. |
| Aggregation switch | NX-OS 9.3(10); BIOS 05.47 | Direct command-output context. |
| Top-of-rack switch | NX-OS 9.3(10); BIOS 07.69 | Direct command-output context. |
| Discovered neighbor | Cisco N9K-C9332PQ | CDP-reported model; not a count of every switch. |
| Server-facing description | Dell R630, 10-drive, ESXi context | Interface-description evidence; not a physical hardware audit or ESXi version. |

The defensible inventory language is personal incident investigation using ARP/MAC, VLAN/trunk, vPC/port-channel and host-uplink correlation across multiple switching layers. A future resume should not say this particular incident was resolved until a closure source is found. It is distinct from the later, resolved OSPF MTU incident.
