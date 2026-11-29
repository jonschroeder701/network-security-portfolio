# P09 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Configured and tested. The migration/fallback configuration was tested successfully. The evidence does not enumerate every rejection, timeout or server-failure case.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P09 Palo Alto administrative RADIUS migration and fallback

**Discussion period and evidence:** 14 August 2026. Source S28. Configuration and successful testing are confirmed.

**Problem being solved:** Move firewall administrative authentication to new RADIUS infrastructure while preserving an old authentication path during transition.

**Personal actions:** Configured new RADIUS server/authentication profiles alongside the old profiles. Created an authentication sequence with the new path first and old path second. Assigned the sequence to the firewall management authentication setting. Reported successful testing of the migration/fallback configuration.

**Technology and complexity:** Palo Alto administrative authentication, RADIUS server profiles, authentication profiles, authentication sequences, management settings, and sequencing of old/new authentication infrastructure. This work intersected management-address and hostname changes in P03.

**Outcome and qualification:** Testing worked. The retrieved evidence does not specify every failure mode tested or prove fallback after an explicit Access-Reject. Timeout/retry behavior and continuation after authentication failure were discussed as configuration-dependent details. Do not claim universal failover behavior or a quantified availability improvement.
