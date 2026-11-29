# P27 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Personally developed and delivered. The October 10, 2025 recording is approximately 83 minutes 28 seconds. Delivery to two technical groups is supported; attendee count, assessments and measured productivity gains are not.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P27 — Palo Alto rule-creation curriculum, documentation and delivery

### Personal contribution and purpose

The user explicitly developed and ran a training class for the Network Services and Network Engineering groups covering Palo Alto rule creation. The recording is dated 10 October 2025 and lasts approximately 83 minutes 28 seconds. This establishes delivered internal technical training and curriculum development, not merely attendance. The exact attendee count, number of classes, participant assessment results and measured productivity benefit are not available.

The training addresses a recurring operational need: engineers must translate a traffic requirement into correctly scoped policy in a hierarchical Panorama environment, choose the right objects and services, avoid unsafe inheritance/order changes, validate a commit and push, and verify traffic behavior. The user had also created team knowledge-base documents on Palo Alto rule implementation, rule standards, Panorama device-group organization and Fortinet policy implementation. Later document revisions should not be treated as the exact version shown in the October class.

### Observed curriculum, with approximate recording ranges

| Approximate elapsed time | Demonstrated topic | Engineering skill evidenced |
|---|---|---|
| 3–11 minutes | Traffic-flow discovery, log filtering, virtual systems and relevant context | Begin from the source/destination path and observed traffic before selecting a rule location. |
| 12–17 minutes | Panorama device-group hierarchy | Explain inheritance and the difference between local scope and higher-level policy. |
| 18–23 minutes | Existing objects/rules and scoped-access examples | Reuse appropriate objects and translate a requirement into limited access. |
| 24–38 minutes | Address/service objects, FQDN objects and resolution | Address object choice, multiple resolved addresses and service representation. |
| 39–45 minutes | Cloning, positioning, tags and descriptions | Rule lifecycle, discoverability and ordered policy behavior. |
| 46–54 minutes | Source/destination criteria, App-ID, application dependencies and services | Distinguish application identification from port allowance and use application-default deliberately. |
| 55–59 minutes | Rule action, security profiles, logging and targets | Connect permission to inspection, logging and intended device scope. |
| 60–66 minutes | Preview and validation before commit | Inspect the actual pending change and resolve errors before committing. |
| 67–76 minutes | Push scope, HA peers, template selection and force-template risks | Avoid unrelated deployment scope and understand local/template ownership. |
| 77–83 minutes | Historical local-configuration exception, Session Browser and troubleshooting | Verify policy/session behavior and understand legacy exceptions. |

The local VPN configuration exception in the historical class was later removed by the user's successful Panorama import project. It must not become a current recommendation to keep those devices locally managed. The training is evidence of teaching the environment as it existed at that time.

### Documentation and operational standards preserved

The authored material covers traffic discovery using logs and supporting path tools; selecting the correct virtual system and device group; pre-rule/post-rule placement; avoiding unnecessary duplicate objects; applying tags and descriptions; disabling/staging new rules when appropriate; distinguishing preparation of a new rule from editing a live rule outside its approved window; using application-aware policy; inspecting application dependencies; applying the intended security/log-forwarding profiles; and limiting commit/push scope to the approved change.

It also covers peer review, task/validation error interpretation, HA peer selection, template ownership risks, locally defined objects and naming collisions, and post-change session/log examination. The user's standards are historical local operating conventions. Broad vendor statements contained in those internal documents should not be republished as universal platform limitations without current vendor validation. The public training outline is reconstructed around durable concepts and clearly marked as newly authored portfolio documentation.

### Leadership and outcome

The supported leadership claim is technical enablement across two engineering/service groups through authored KBs and delivered instruction. Related weekly updates include a three-hour one-on-one mentoring session and later coaching on traffic flows, Palo Alto policy and routing. These are separate mentoring activities, not an invented headcount of direct reports. No formal people-management role, performance evaluation authority or training-completion certification is established.

## October 21 hardware, software and date additions

### VD029 — Palo Alto platform families visible in authored implementation KB

**Recorded detail:** PA-850; PA-3250; PA-3260; PA-3440; PA-5220; PA-5260; PA-VM

**Date/context:** KB revision metadata retained in the source register

Platform-family evidence from the rule implementation/push-scope screenshots. GUI filter counts are not physical appliance counts and do not establish separate hardware refresh projects.

**Sources:** D0458, D0463 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

