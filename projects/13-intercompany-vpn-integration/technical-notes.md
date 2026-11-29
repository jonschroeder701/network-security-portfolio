# P13 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Connectivity delivered; later phases bounded. Temporary tunnels and some connectivity worked. The route-distribution gap and phased delivery plan were identified; not all downstream postchecks or later interconnect phases are recorded.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P13 Temporary intercompany VPN, routing, and firewall integration

**Personal work:** The user directly confirms setting up VPNs, routing, and firewalls to provide temporary connectivity between merging organizations. In the May session, the user offered to prepare the initial change request, proposed staging disabled tunnel configuration, identified uncertainty about the remote public endpoint, and pursued communication with the remote organization. In July, the user framed/recorded the routing investigation, examined Nexus configuration, documented the procedure in OneNote, questioned the safety and placement of prefix-list matches, brought in experienced engineers, and clarified near-term versus later migration work.

**Problem and complexity:** A remote development prefix reached a legacy routing domain and one differently attached local site but was absent from the branch-facing VPN environment. The target direct hosted-workload-to-DCI interconnect was not built in that location. The working path crossed Palo Alto VPN/firewall roles, a FortiGate core, Cisco Nexus DCI routing, OSPF/BGP boundaries, branch-specific VPLS distribution, and potentially an Azure-connected path. The team confirmed OSPF → BGP → OSPF → BGP distribution for the branch paths requiring the final BGP advertisement. The last transition did not apply uniformly to every branch.

**Technologies:** IPsec/IKE, tunnel interfaces, virtual routers, BGP peer groups/import/export/redistribution, OSPF, static-route-to-BGP planning for Azure, prefix lists, route maps, SecureCRT, OneNote, Teams, Panorama/local policy boundaries, and change control. PA-3260/PA-3440 interfaces and a FortiGate route monitor are visible in the evidence; model visibility is not upgrade/deployment ownership.

**Additional peer workbook:** Identifies PA-3260 on one side and FortiGate on the other, with preshared-key authentication as the requirement. Proposed phase-one integrity differs (SHA-256 versus SHA-512), as do DH groups (5 versus 14); encryption notation also differs. Phase two agrees on tunnel mode, SHA-512, AES-256-cbc, enabled PFS and a 3,600-second lifetime, but its PFS group is unspecified. Public endpoints and other fields are blank. Preserve this as planning/coordination evidence, not negotiated-state proof or the root cause of the later routing problem.

**Outcome:** The existing tunnel and some connectivity were described as working by July. The team diagnosed the downstream route gap, confirmed the required redistribution direction, and agreed on a phased plan: immediate route propagation using existing connectivity; later hosted-workload interconnect migration; then reassessment of additional/relocated tunnels. The recordings do not show completed downstream postchecks or the later phases. Another engineer owned specific pre-existing prefix-list changes and volunteered for the July CAB; preserve those distinctions from the user's own contribution.

**Scale:** Two organizations and two dated VPN sessions; one remote prefix repeatedly traced; two DCI touch points and two VPN devices discussed; three proposed delivery phases. Exact branch/device/application/user totals, implementation hours, outages avoided, and business savings are unknown. Full attribution, evidence timestamps, decisions, and open fields are in `Intercompany_VPN_Experience_Evidence_Addendum.md`.


---

### P13 Intercompany VPN workbook and routing expansion

The user-maintained workbook has five populated sheets: firewall policy in both directions, routing in both directions and VPN changes. Creator/last-modifier metadata identify the user. This strengthens documentation ownership but does not prove every listed action was implemented.

The matrices distinguish Panorama device-group and local policy, Prisma sources, Azure/VDI sources, core/Internet/VPN tiers, hosted-workload environments, branch edges and a remaining legacy firewall. One transposed view includes 15 enforcement-location columns. The two table orientations overlap; they are not twice as many distinct rules.

Actions include expanding existing rules, adding rules, enabling previously disabled policy, replacing narrow VDI naming with broader Azure naming, reusing objects/groups and identifying no-change or uncertain locations. Blank/question-mark entries and coloring are not a universal acceptance log.

The later routing area lists 16 source-prefix rows. Fifteen have populated firewall action notes; the final row does not. The VPN sheet lists 15 source-prefix rows. Preserve this discrepancy rather than claim 16 installed selectors. Actual prefixes are omitted.

Repeated actions add source scope to BGP export matching and to an OSPF-to-BGP redistribution filter in the hosted Internet virtual router. Selected branch/legacy devices also need routes toward the remote VPN network. DCI work attaches the intercompany prefix list to the appropriate OSPF-to-BGP route map. Because a direct interconnect was incomplete, the path needed to cross an existing OSPF domain, BGP transit and downstream OSPF/branch VPN routing.

The VPN sheet calls for proxy IDs for new subnets and explicitly no changes to the IKE gateway, IKE crypto or IPsec crypto profile for this expansion. This is a selector/routing/policy delta on an existing connection, separate from earlier peer-crypto planning.

The additional approximately 64-minute recording shows matrices, logical routing drawings, Palo Alto export/runtime routes, interface inventory and a redundant physical topology. Without a transcript, it does not establish who entered every change or what was agreed verbally. The archive later reports no new issues, and the user directly confirms implementing temporary merger VPN/routing/firewall connectivity. Every workbook cell and subsequent merger phase still lacks individual acceptance evidence.

## October 21 hardware, software and date additions

### VD010 — Cisco ISR routing reference

**Recorded detail:** ISR4351/K9; IOS XE configuration version 16.9; boot statements 16.09.05 and 17.03.05

**Date/context:** Last configuration change 2026-06-08 15:50:18 UTC

Hardware PID and two configured boot image paths are directly present. The second boot statement is not evidence of a completed 17.3.5 upgrade.

**Sources:** D0561 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD011 — Cisco Catalyst edge routing reference

**Recorded detail:** C8500L-8S4X; IOS XE configuration version 17.6

**Date/context:** Last configuration change 2026-06-15 14:51:49 UTC; NVRAM update 2026-06-03 14:31:31 UTC

Direct PID and configuration-version observations. An exact installed patch release is not supplied in these fields.

**Sources:** D0564 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD012 — Cisco Catalyst enterprise routing/switching reference

**Recorded detail:** C9300-48T; two provisioned members; IOS XE configuration version 16.12

**Date/context:** Last configuration change 2026-06-03 07:28:07 PDT; NVRAM update 07:28:08 PDT

Separate context from the 17.5 six-site-refresh reference. Do not apply one version to every C9300 project.

**Sources:** D0565 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

