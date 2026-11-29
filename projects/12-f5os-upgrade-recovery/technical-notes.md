# P12 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Rollback, retry and link recovery completed. Later evidence confirms vendor-assisted recovery/rollback, successful retry and F5 optic replacement restoring links and tenants. This supersedes the earlier unresolved-upgrade snapshot.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### AU18 F5OS upgrade failure, TAC recovery and optic replacement

Older F5OS/MFA behavior motivated upgrades. One site succeeded; another failed with inconsistent startup/running software. The user engaged F5 support for recovery/rollback. A retry succeeded after correcting a tenant-console Remote GID role conflict. Tenants were shut down before host upgrade. Private role identifiers and recovery credentials are omitted.

After the upgrade, the internal port channel toward Nexus cores failed because installed third-party 40G optics were not accepted by that observed platform/code combination. The user visited the data center, replaced the optics with suitable F5 optics, restored links/tenants and checked other appliances. This is a specific compatibility incident, not a universal statement about all F5 releases or third-party optics.


---

### F5 host/tenant, authentication and platform troubleshooting

An affected F5OS-A 1.7.0-8741 host was compared with a working 1.8.3-23453 host. RADIUS plus FortiToken succeeded through SSH while GUI login failed despite backend authentication success. Local GUI login worked. The comparison included remote role/GID behavior; standard role IDs are public platform values, but no organizational authentication attributes or secrets are needed in the portfolio.

A separate tenant-startup investigation involved BIG-IP tenant bundles labeled 17.1.1.4 and 17.1.2.2, 2/4 vCPU allocations, 7,680/14,848 MB RAM and 82/86 GB storage contexts. Tenants stayed Starting/Pending and compute readiness failed. Events included Multus `FailedCreatePodSandbox` and Unauthorized errors, including CoreDNS context, despite apparently healthy cluster status/no alarms. Alternative accounts and redeployment did not resolve the captured problem. An assistant suggested a K3s/service-account state issue; the user did not confirm that as the root cause. Preserve it only as a diagnostic hypothesis.

The user shut down tenants before F5OS host upgrades. Later evidence confirms vendor-assisted rollback after a failed upgrade, correction of a tenant-console Remote GID conflict, a successful retry and onsite optic replacement restoring links/tenants. These completed outcomes supersede older inventory entries that ended at the failure. They do not demonstrate that every related tenant-startup problem had the same cause.

A 15 September pool-member issue showed unhealthy monitors while the VIP still forwarded traffic. Firewall evidence showed self-IP traffic reaching a backend that reset connections; application-owner follow-up was required. Monitor status, VIP forwarding and server resets were assessed separately. The record does not identify a final application fix.

The February working session covers LTM pools/members, monitors, virtual servers, HTTP/TCP profiles, client/server SSL profiles, certificates, certificate chains, DigiCert/DNS validation and later Prisma Browser user/group assignment. Much of it is a colleague demonstration. It adds technical exposure and collaborative troubleshooting context, but is not evidence that the user personally configured every displayed object or that the session belonged to the later API project.

## October 21 hardware, software and date additions

### VD020 — F5 host internal platform components

**Recorded detail:** Flannel 0.13.1; Multus 3.7.0; Kubevirt stage 2.7.2; K3SClusterInstall stage token 1.21.1.1.10.2

**Date/context:** Recorded installation-stage timestamps 2025-01-22 21:14:59–21:16:52; tenant-pending evidence 2026-08-26T23:07:03Z

Observed embedded platform component/stage strings in F5 diagnostics. These do not establish standalone Kubernetes administration or that the user installed the components in January 2025. The long K3S token is preserved without reinterpretation.

**Sources:** D0510, D0511 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD027 — F5 BIG-IP GUI version and allocation

**Recorded detail:** 17.1.3.2, Build 0.0.32, Point Release 2; CPU Count 8; Active CPUs 4

**Date/context:** 2026-08-17 15:37 PDT shown in GUI

Visually verified screenshot shows online/standby and in-sync at that instant. It does not establish the entire upgrade sequence or a performance outcome. The build number now supplements the earlier abbreviated PR2 notation.

**Sources:** D0538 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

