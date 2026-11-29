# P25 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Participation / pilot planning; rollout unverified. Onboarding participation is confirmed. Final pilot population, enforcement results and rollout completion are not established; the group implementation task is not a personally completed task.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P25 — Prisma DLP/CASB onboarding and endpoint-access integration

The September 24 ServiceNow notifications describe replacing Proofpoint ITM/DLP agent and CASB capabilities with Palo Alto Prisma Access Agent and CASB. The business driver was the incumbent contract ending in November, with DLP required for applicable compliance obligations. The notification date places that planning in 2026; it does not establish a final contractual expiration day or completed migration.

The documented division of responsibility is clear: network engineering builds and maintains VPN access; endpoint management removes old clients and deploys the new client through Microsoft Intune; information security builds and maintains DLP rules and handles resulting alerts. The new agent was also intended to replace GlobalProtect. These are project responsibilities across teams, not a claim that the user independently deployed Intune packages or authored every DLP policy.

The user explicitly reported joining the **October 15, 2026 DLP/CASB Strata Cloud Manager deployment-onboarding session**. This updates the older inventory wording that participation was only sought. Other retained planning context includes a test profile, proof of concept in the production tenant, installer/pilot work, plugin considerations and QUIC-related traffic-control discussion. Final pilot population, successful rollout count, DLP ruleset, CASB application inventory, agent build and enforcement results are not established.

The ServiceNow implementation task found for this project was assigned to the network group, not personally to the user in the available notification. The user's onboarding statement supports participation; do not list the group task as a personally completed task. Likewise, a Cloud Services plugin version seen in the adjacent logging incident is not automatically the DLP agent, CASB or data-security-plugin version.

## October 21 hardware, software and date additions

### VD001 — Panorama Enterprise DLP plugin

**Recorded detail:** 5.0.4

**Date/context:** 2026-10-08 08:50:19; 2026-10-14 08:54:36 and 09:16:34 (device clock; timezone not supplied in these lines)

Explicit dlp: dlp-5.0.4 in show-system output. This establishes a plugin observation, not PAN-OS 5.0.4 or a completed DLP/CASB rollout. It does not retroactively identify the ambiguous 5.0.4 reference in a separate meeting.

**Sources:** D0097, D0064, D0065 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

