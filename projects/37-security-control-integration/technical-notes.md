# P37 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Mixed implemented controls and request scope. An enterprise App-ID block-list rollout was later confirmed without reported outages. Fourteen tagged change records include additional planned/canceled/blocked validation work; they are not fourteen completed security deployments.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P37 — Security-control and authorized assessment enablement

The user created or handled explicit malicious-App-ID deny policies, source restrictions for public-facing legacy firewalls, threat-profile corrections, authorized penetration-test network access, Rapid7/InsightVM engine/console/agent dependencies, NodeZero assessment access, CrowdStrike cloud reachability and Cribl/Wiz alerting connectivity. A request to restrict more than forty legacy public endpoints to selected geographic sources is request scope, not proof all endpoints were changed or a measured attack reduction.

The records preserve why security validation could remain blocked: CrowdStrike endpoint agents were not yet installed on migrated Azure servers, preventing acceptance tests despite expected network allowance. Several assessment requests were canceled. Enabling approved testing does not establish that the user performed the penetration tests, authored detections or owned compliance certification. The defensible experience is firewall/security integration, least-privilege requirement review and cross-team validation.


---

### AU02 Security baselines and change discipline

The archive reports malicious/high-risk App-ID blocking and an interzone-default action change implemented in Shared policy. Later conversation confirms environment-wide deployment of an enterprise App-ID block list without outages. Earlier private/public intrazone reset/drop proposals are not all proven implemented solely by the later shared-policy statement.

The user proposed recurring checks for rule tags/placement and an application-owner review period for old policy. A proposed 90-day process is not 90 completed days or a quantified risk reduction. Naming standardization and explicit host-prefix notation improved consistency without supplying a new object count.

In a Kafka incident, the user corrected a missed approved change by cloning the VPN policy to the core scope, changing zones and replacing a port-only rule with Kafka App-ID and application-default. The requester tested successfully. A subsequent new destination was treated as new scope: the user confirmed blocks and directed the requester to the correct firewall-change request. A Jenkins destination-group/URL-filtering rule was separately implemented and only intended traffic matched, according to later confirmation.
