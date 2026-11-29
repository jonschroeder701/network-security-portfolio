# P07 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Resolved application-format incident. A malformed request containing an unencoded space produced a Bad HTTP version violation. Application-side URL reformatting/encoding resolved the case. Logging attachment was personally performed; application code authorship is not claimed.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P07 F5 WAF rejection diagnosis and logging improvement

**Discussion period and evidence:** 12 through 13 August 2026. Source S27. This includes a confirmed configuration action and an application-side resolution.

**Problem being solved:** An application request was rejected by F5 before reaching the expected downstream application gateway. The browser displayed a WAF rejection page with a support ID, but request-log visibility was insufficient for straightforward correlation.

**Technology:** BIG-IP 17.1.3.2, LTM virtual server, ASM/WAF blocking policy, an automatically generated LTM policy, security logging profiles, tmsh, ASM-related logs, application request events, and HTTP request parsing.

**Personal actions:** Inspected virtual-server and policy configuration, system version, and available ASM logs. Shared evidence that the relevant ASM policy was active/blocking, with no attached security logging profile and no iRules in that inspected configuration. Enumerated logging profiles. Attached the built-in Log all requests security profile to the affected virtual server with tmsh and verified attachment. Used live-user reproduction and application-request lookup to investigate the rejection.

**Diagnosis and collaboration:** The observed violation was Bad HTTP version. The request contained a malformed, unencoded space in a query value. The application reformatted/encoded the URL, and the user reported the issue fixed. The application-side correction is the known remediation; do not claim the user personally changed application source code.

**Scale and outcome:** One documented application-path incident. Request logging was enabled for diagnosis, the malformed request was identified, and corrected request formatting restored the use case. No measured MTTR, transaction volume, performance gain, or long-term retention outcome was provided. Persistent logging and high-volume remote logging were discussed afterward but not confirmed implemented.
