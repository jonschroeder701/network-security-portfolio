# Synthetic addressing and naming

All values below are new portfolio fixtures. They are not original or anonymized one-for-one production addresses. The examples preserve functional role and subnet relationships; they are not turnkey deployments.

| Lab purpose | Prefix | Gateway / use |
|---|---|---|
| Legacy management site A / B | 10.60.0.0/16, 10.61.0.0/16 | Reserved fictional management space |
| New management site A / B | 10.62.0.0/16, 10.63.0.0/16 | Reserved fictional management space |
| QA/UAT and routing examples | 10.64.0.0/16 through 10.69.0.0/16 | Reserved by role in individual fixtures |
| Platform management roles | 10.80.10.0/24 through 10.80.15.0/24 | Six distinct roles; gateway .1 each |
| Storage/database/host management | 10.81.10.0/24 through 10.81.13.0/24 | First two L2-only storage roles have no SVI; database/management gateway .1 |
| Application QA / UAT / production | 10.82.10.0/24, 10.82.20.0/24, 10.82.30.0/24 | Isolated environment roles, gateway .1 |
| Home LAN PAC exception | 192.168.50.0/24 | Explicit local DIRECT exception in the synthetic PAC |
| Illustrative public egress/VIPs | 192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24 | Documentation-only, not Internet-routable endpoints |

The fixture [network register](../resources/examples/network-intent.json) gives exact subnets, VLAN IDs, gateways and host assignments. A missing gateway means none is specified for that role; the tool does not invent a routed storage SVI. Parent reservations and child example networks are not simultaneously configured interfaces.

Names use `example.net` and functional labels such as `dc-a-oobm-fw-01.example.net`, `dc-b-api-gw-01.example.net`, `qa-waf-vip.example.net` and `ops-log-worker-01.example.net`. The examples use subdomains consistently but do not create DNS records.

P04 gateway migration preserves existing addresses by design: the same synthetic gateway transfers ownership rather than changing arbitrarily during cutover. P20 preserves six separate platform roles. P21 preserves four roles and only two routed SVIs. P22 preserves lifecycle-environment separation. Diagram labels describe roles and do not assert physical counts absent from evidence.

Literal 0.0.0.0/default-route and standard masks/private-space constants may appear in code. Four-component product versions such as 17.1.3.2 are documented software observations, not network endpoints; the validator keeps an explicit allowlist rather than blindly rewriting them.
