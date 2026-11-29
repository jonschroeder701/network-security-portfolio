# P34 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Mixed resolved, partial and open cases. 59 records are tagged to this workstream. Examples include successful return-path correction, partial DPA testing and an AKS flow whose network closure did not establish overall application success.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P34 — Multi-platform connectivity troubleshooting and service restoration

The work notes show systematic separation of forward policy, return routing, application listeners, identity matching, DNS and threat inspection. Tools and methods include Panorama traffic logs, App-ID/port checks, security-policy-match tests, traceroute, nslookup, PowerShell Test-NetConnection, user-assisted application tests and cross-platform policy/path comparisons. The user traced paths through Barracuda, FortiGate, Palo Alto core/Internet/VPN tiers, Prisma and cloud networks rather than assuming one firewall was the only enforcement point.

Specific incidents and outcomes preserved in the ledger include:

- **Return-path routing:** a January 24, 2025 personal note records correction of a routing issue under a related change followed by successful user testing. The original prose calls it asynchronous routing; the described problem is a return-path asymmetry. Preserve this as an interpretation of the symptom, not a verbatim technical label from the source.
- **Probe behavior versus application behavior:** PowerShell Test-NetConnection probes triggered FortiGate reconnaissance protection during one investigation. The user requested testing with the actual application. This explains why a port probe alone was not accepted as proof of an application-policy failure.
- **Remote endpoint or server isolation:** multiple investigations found allowed outbound sessions with no return packets or server-reset/closed-port behavior. The user asked for remote allowlist or server-listener verification. Remote-side fault was a hypothesis unless later confirmed.
- **Prisma versus legacy access:** a January comparison found a file-transfer path working through the legacy VPN but blocked through Prisma. This narrowed the path difference; it does not prove every Prisma issue had the same cause.
- **SolarWinds DPA:** July 29 notes record successful testing for the listed non-Azure servers while Azure access still failed because of an unexpected hosted Internet-firewall hop. The user staged a further rule for the next maintenance window. This is partial success with an identified remaining dependency.
- **Azure AKS SFTP:** October 2025 notes showed policy allowance and return traffic for the requested port 5222, while application-side AKS connection-policy work remained. The requester authorized network closure; that does not establish the complete application deployment succeeded.
- **SCCM/MECM inspection:** an allowed security policy could still be affected by a threat profile. The investigation identified SMB brute-force threat ID 40004, Apps and Threats release 8947-9281, internal-versus-Internet profile differences and a client/server-direction correction. This is security-profile troubleshooting, not simply adding another allow rule.
- **Keycloak/cloud dependencies:** the user compared FQDN resolution across firewalls/data centers, added known destinations where needed and staged `google-base` policy rather than treating a broad wildcard request as the first answer. Final end-to-end success is not established for every related request.
- **Prisma split-tunnel reachability:** the user created a correction removing a legitimate corporate /24 from mobile-user gateway exclusions. The request alone is not proof of successful client retesting.
- **Routing maintenance:** records cover BGP export-list consolidation, OSPF redistribution changes, a Cisco ASA routing loop involving a /13 route/next hop, Azure inter-network routing investigation and a post-power-event DMVPN route-restoration request. The latest request lists four /16 corporate/Prisma networks; it does not establish final restoration.
- **Multimedia access:** a camera-management GUI was reachable while video streaming still failed; additional ports 20111–20129 and vendor input were involved. Do not reduce this to a generic web-access success or invent final streaming validation.


---

### AU04 DMVPN, OSPF and EIGRP routing

The user mapped DMVPN connections and examined each site's Prisma route. Injecting a static into EIGRP initially caused a site issue because customized external-EIGRP preference affected path selection. The user worked through scoped statics and redistribution while avoiding unintended propagation.

An archive checkpoint reports 36 of 40 sites routed, later reducing the exceptions to inaccessible or unverified sites. Some asymmetric paths were deliberately deprioritized where no browser application required them. Another site received OSPF advertisement of both Prisma networks. Those sequential counts are not additive.

Later direct conversation confirms successful EIGRP/OSPF configuration with floating statics across a large enterprise/DMVPN environment, including resolution of Prisma/GlobalProtect route redistribution without outages. The design favored local OSPF with redistributed backup reachability and required route-preference changes before advertisement, with no spoke changes as a constraint. Conditional advertisement/withdrawal and SLA reachability were considered; do not call every discussed mechanism implemented.

The user checked the OSPF database and OSPF RIB while a static route prevented the dynamic route appearing in the main routing table. Approximately 50 successful prefix-list-to-route-map attachments are directly confirmed, as is a BGP soft reset without outages. These repeated references describe one bounded experience count, not 100 attachments.


---

### Network and operational incidents with bounded outcomes

| Case | Personal/observed work | Latest supported result |
|---|---|---|
| OSPF adjacency over DCI | Compared MTU expectations; changed DCI interfaces to match core jumbo MTU | Adjacency restored. Separate from the 2025 ARP/MAC incident. |
| TAP/packet-monitoring recovery | Traced cabling, reseated/replaced optics and investigated lost startup configuration after reboot on a PFS5100 context | Management/ports restored in part; RADIUS still failed and approximately −40 dBm optical readings remained in the record. No blanket full-service restoration claim. |
| Kafka connectivity | Replaced an inappropriate port-only assumption with application-default handling in the relevant policy | Test succeeded; retain scope of that flow. |
| Warehouse ESXi after power event | Observed ICMP but missing expected TCP, removed a GlobalProtect exclusion, attempted switch access | Still required onsite power/access help; no closure. |
| New partner connectivity | Implemented requested network connectivity | Reported complete. Exact scale/outage metrics absent. |
| Event-messaging/SQL dependencies | Implemented network access for cloud event-messaging and SQL dependencies | Awaiting application/user acceptance. |
| Remote RDP origin difference | Compared allowed/no-return path, switch ACL state, host firewall, kill switch and proposed packet capture | Open at latest update. |
| Azure registry pulls | Compared sporadic response path against another functioning Azure flow | Cloud/Microsoft escalation open. |
| Encrypted-access standards | Declined an unencrypted HTTP exception and recommended TLS; involved security on a Telnet/overlapping-address request | Security decision/escalation, not implementation of the requested insecure access. |
