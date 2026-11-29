# P21 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Architecture and network deployment confirmed. Personal architecture/deployment is confirmed. Later snapshots show the four VLAN roles active and database/management SVIs up/up at three captured sites; storage replication and failover acceptance are not supplied.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P21 StorMagic application network architecture and deployment

### 1. Personal work and project outcome

**Directly confirmed:** The user performed the architecture and deployment for this StorMagic/application initiative. The attached switch configuration provides concrete detail for the networking portion: storage and mirror segmentation, database and systems-management networks, routed interfaces, server/management access ports, trunk extensions and validation commands.

**Problem:** Add infrastructure for a new application workload while providing separate storage, replication/mirror, database and administrative connectivity in an existing Cisco switching environment. Integrate the new VLANs with existing uplinks rather than flattening the roles into the legacy application network.

**Outcome:** Personal architecture/deployment is confirmed by the user. Later workbook snapshots show the four relevant VLAN roles active at three captured sites and the database/management SVIs up/up. The batch does not provide storage-software configuration, replication-health output, database-cluster acceptance, server-link aggregation settings, throughput measurements or a storage failover test. These limits qualify the evidence; they do not negate the confirmed deployment work.

### 2. Four network roles and Layer 2/Layer 3 boundaries

| Role | Configuration evidence | Preserved boundary |
|---|---|---|
| StorMagic iSCSI mirror | A dedicated VLAN is created/named and added to two existing trunk/port-channel allowed lists. | No SVI for this storage role appears in the supplied change file. Do not invent a routed storage gateway or firewall path. |
| StorMagic iSCSI | A separate VLAN is created/named and extended across the same two uplinks. | Storage connectivity is distinct from mirror traffic. No MTU, storage multipath, throughput or storage-network isolation test is shown. |
| Database/Cassandra | Dedicated VLAN and an addressed SVI; eight switch access-port assignments for four named database hosts. | Four hosts are represented by one port on each of two stack members. This does not establish the host bonding mode or a Cisco server-facing port-channel. |
| New systems management | Dedicated VLAN and an addressed SVI; four access ports labeled for iLO management. | Management attachment is separate from the database ports. The exact chassis-to-management mapping is not supplied as a complete inventory. |

The two database/management SVIs are the only new addressed SVIs in the change file. The storage VLANs are present at Layer 2 in this evidence. VLAN separation is not equivalent to a demonstrated end-to-end security isolation policy; no complete east-west firewall/ACL audit is included.

### 3. Physical and switching implementation detail

The configuration assigns **eight database-facing access ports** across two switch-stack members: four database hosts, each with a port on both members. It separately assigns **four iLO management access ports**, with two on each member. That is **12 physical access-port assignments** in the supplied change scope.

The changes create **four VLAN roles**, configure **two routed SVIs**, and extend **two existing trunk/port-channel interfaces** to carry the new VLAN set. The file does not create those uplink port-channels from scratch or specify their aggregation negotiation mode. Do not import the LACP mode from the separate firewall-staging transcript into these storage uplinks without evidence.

The access-port commands identify interface mode, VLAN membership and role-oriented descriptions. Exact port numbers, hostnames, VLAN values, addresses and subnet masks are omitted. The design spreads the represented host data connections across switch members, but the source does not prove independent power paths, independent control planes, server teaming, a particular storage multipath policy or tested end-to-end redundancy.

### 4. Verification and later state evidence

The change file includes verification commands for the affected physical interfaces, new database and management SVIs, relevant existing SVIs, IP-interface summary and VLAN membership, followed by a configuration-save command. Those are explicit validation/save steps in the supplied artifact; it does not include their successful output or a storage-service acceptance test.

The broader reference workbook provides additional state evidence:

- Three populated VLAN tables contain all four storage/database/management roles marked active: **12 VLAN-role observations across three sites**.
- Three core snapshots show the new database and management SVIs up/up: **six routed-interface observations across three sites**.
- The new platform's six SVIs appear alongside these two, helping explain the overlapping go-live and infrastructure work without collapsing the two projects.
- At one site the separate port-status snapshot still shows the database/iLO port positions not connected, even though VLAN membership is documented in another tab. Configuration presence and link state are different facts; the batch does not establish that all four database hosts were online at that snapshot.

These observations support deployed network configuration and illustrate why per-source timing/state matters. They are not contradictory proof that the user did not deploy the project, nor proof that every component was fully accepted at every site.

### 5. Responsibility and technology inventory

**Architecture/design:** Segmented storage, mirror, database and management roles; chose additional VLAN/subnet/routed-interface structure; integrated new networks with existing switching and uplinks. The user confirms broader architecture and deployment; exact storage-software decisions remain undescribed.

**Cisco / routing and switching:** VLAN creation, switchport access configuration, descriptions, SVI addressing, existing trunk allowed-list changes, distributed port allocation across stack members and CLI validation/save planning.

**Data center / server integration:** Network attachment requirements for four database hosts and four out-of-band management connections; coordination of storage connectivity with application infrastructure. This evidence does not independently establish racking, server installation, operating-system configuration or RAID/storage provisioning for this project.

**Network security:** Role separation and dedicated management connectivity. The related TKG/firewall workbook contains restricted administration and database-access requirements, but those should not be treated as a complete StorMagic-specific firewall policy without a source mapping.

**Tools and technologies:** Cisco switching/CLI, VLANs, SVIs, trunks/port-channels, iSCSI, StorMagic, Cassandra/database-network context, iLO/out-of-band management, spreadsheet reference documentation and configuration review.

**Documentation/process:** A repeatable change file with implementation steps, target-interface checks and save command; complementary VLAN/SVI/port snapshots in the network workbook. No measured labor saving, automation execution count or user-authored Python/Ansible/Terraform code is established by this file.

### 6. Quantifiable scope and use in later resumes

| Measure | Supported value | Exact meaning |
|---|---:|---|
| New network roles in the supplied change | 4 | Storage mirror, storage access, database and systems management. |
| Addressed SVIs in the change | 2 | Database and management; storage roles have no SVI in this file. |
| Database hosts named in port assignments | 4 | Each represented on both switch-stack members. |
| Database access-port assignments | 8 | Two per represented database host. |
| Out-of-band management access-port assignments | 4 | Four iLO-labeled ports, distributed across the two members. |
| Total physical access-port assignments | 12 | Eight database plus four management. |
| Existing trunks/port-channels extended | 2 | Allowed VLAN lists amended; not two newly built aggregates. |
| Sites with supporting VLAN/SVI snapshots | 3 | Documentary coverage, not a confirmed total rollout count. |

The appropriate contribution is personal network architecture and deployment supporting StorMagic/application infrastructure, with concrete segmentation, routing, uplink and host-management attachment work. Avoid unsupported claims such as deploying the storage software, tuning Cassandra, delivering a particular IOPS figure, configuring jumbo frames, achieving zero downtime or validating synchronous-replication failover.

### 7. Sources and portfolio use

U-RG provides the direct personal architecture/deployment statement. RG-20 is the complete switch change file. RG-11 supplies later VLAN, SVI and port-state context. RG-07 provides adjacent platform/database firewall requirements. The shared source register in `Barracuda_to_FortiGate_Migration_Evidence_Addendum.md` describes review coverage.



---

### P21 follow-up evidence reconciliation

### 8. Follow-up batch reconciliation

Reviewed 25 September 2026. The additional firewall-migration working sessions, platform allocation plan and core-interface snapshots do not establish a new StorMagic software operation, storage deployment count, storage failover result or throughput measurement. References to legacy storage interfaces and an older reserved/database subnet are not enough to identify an additional StorMagic implementation.

The user's direct confirmation of StorMagic/application architecture and deployment, and the four-role/two-SVI/server-port details already preserved above, remain the supported record. The new platform plan adds coexistence/reservation context; its older database annotation must not overwrite later observed database and management SVIs. No storage-specific implementation is attributed to the user solely because a generic storage-labeled interface appears in a core port map.
