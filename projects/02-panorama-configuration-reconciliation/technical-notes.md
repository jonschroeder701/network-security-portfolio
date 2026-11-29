# P02 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Completed; zero downtime reported. Later direct confirmation establishes successful import, reconciliation, synchronization and push with zero downtime. Local rule changes were no longer required for the migrated scope.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### AU15 Central-management reconciliation and push recovery

The archive later confirms the local VPN configuration imported to Panorama, moved to the proper device group/template and fully synchronized, eliminating the need for local rule changes. Cleanup continued. Later direct confirmation adds the sequence: local-object renaming, import, Shared-object conversion, rule relocation, template merge, Expedition deduplication, commit/push validation and zero-downtime completion.

A missing GlobalProtect split-tunnel exclusion reference was removed and the commit revalidated. Administratively disabled template pushes were enabled through CLI and succeeded. Undefined Panorama variables were defined and deployed successfully. An offline/internet plugin-validation commit failure was resolved by updating the Cloud Services plugin. An invalid-object push was traced to a device removed from its expected device-group/template assignment and corrected by reassignment.

After upgrade disconnections, the user restored Panorama connectivity using SC3 reset/device-state and management-service recovery steps and created a KB, video and internal reference page. These are separate failure modes, not one generic push error. Exact sensitive object and device names are omitted.

## October 21 hardware, software and date additions

### VD019 — Panorama cached/template configuration detail versions

**Recorded detail:** 10.2.3; 11.0.0; 11.0.2; 11.0.3; 11.1.0; 11.1.2; 11.1.5; 11.1.6; 11.1.9; 11.1.12; 11.1.13; 11.1.16; 11.2.7; 11.2.10

**Date/context:** Device-state source archives; per-member snapshot timestamps not treated as a common deployment date

Archive members contain historical template/detail-version attributes. These values must not be flattened into a list of simultaneously running releases. Generic content minver attributes were excluded.

**Sources:** D0518, D0519, D0520, D0521, D0526, D0529, D0531, D0553 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

