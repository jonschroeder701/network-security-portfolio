# P41 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Migration supported; overlapping cleanup work. The earlier detailed account supports cross-manager migration and reconciliation. P41 is a new index label for existing work, not a second identical migration added to P14 totals.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P14 / P41 — Panorama cleanup, hosted-firewall migration and staged configuration governance

The change history supplies a much clearer sequence for the hosted-firewall migration and ensuing cleanup. A phase-one request in January 2025 anchors the cross-Panorama move. Phase two addressed duplicate objects after two firewalls were brought into the destination manager. Some requests describe thousands of duplicate objects; that is a reported problem scale, not a verified number of objects deleted. It does not replace the user's separate approximately 2,000-rule review count, and objects and rules must not be added together.

The user created recurring changes for Expedition merges, log-forwarding/security-profile standardization, removal of obsolete profiles, rule movement into tiered device groups, reassignment of firewalls to device groups, UAT rule movement, and final configuration cleanup. The earlier source scripts establish personal authorship and the importance of dependency order and complete device-group coverage. The source scripts and the service-change requests are complementary evidence of the same work, not separate sets of scripts or separate migrations.

Phase five changed emphasis from configuration reconciliation to individual-rule security. The documented no-hit process was to disable rules after 100 days without hits and mark them for deletion after another 100 days. Later requests explicitly reset rule-hit counters, so a future analysis must use the correct observation baseline. A no-hit threshold does not prove a rule was safe to remove without owner/context review, and the requested schedule does not prove every disabled rule was eventually deleted.

Further cleanup organized rules by group-by tags, staged new device groups, attached correct logging/security profiles across device groups, and separated Internet rules into post-rulebases from non-Internet rules in pre-rulebases under the team's stated convention. The stated operational problem was configuration drift and rulebase disorder that made troubleshooting and rule creation cumbersome. Another series addressed temporary broad rules that had persisted: obvious restrictions first, then traffic-log-guided refinement. These details support security engineering and process improvement; no measured time saving or incident-reduction percentage was supplied.

Physical migration work remains distinct. The user created changes for moving hosted-firewall ports to the target infrastructure tier, cleaning up TAP connections and resetting unused switch ports. Separate changes removed redundant local rules and objects that duplicated centrally pushed configuration. The user's earlier detailed account of disconnecting the old manager, making configuration local, importing to the new manager, removing template settings that belonged locally, resolving commit/push errors, merging into existing device groups/templates and deduplicating remains authoritative. P41 is a new index label for this existing physical/cross-manager work, not a new claim that a second identical migration occurred.

**Known outcome and scale:** the user's broader cleanup account records approximately 2,000 rules reviewed, about half edited to improve security, approximately 200 unused rules disabled, and weekly four-hour sessions until finished. Do not multiply these totals by the number of change windows, convert four hours per week into a total duration without a start/end range, or assign all estate-wide results to one individual change. Earlier smaller checkpoints, including manual reference work in approximately 250 of 300 rules, may overlap this total.

## October 21 hardware, software and date additions

### VD022 — Hosted firewall content/plugin inventory

**Recorded detail:** PAN-OS 11.1.5-h1; DLP plugin 5.0.0; Applications/Threats 8935-9214; Antivirus 5071-5590; WildFire 946008-949962; URL filtering 20241122.20036

**Date/context:** 2025-01-22 10:53:53 PST filename timestamp

The CSV identifies each field separately. Content versions and plugin version are not operating-system versions. Four appliances are represented by eight virtual-system rows, as already reconciled.

**Sources:** D0285 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD026 — Cleanup precheck Panorama VM runtime

**Recorded detail:** PAN-OS/Panorama 11.1.6-h3; VMware ESXi VM mode; 16 CPUs; GUI-reported RAM 65 GB; device-license capacity 100

**Date/context:** Precheck screenshot; capture date not visible

Visually verified manager tooltip. RAM is retained exactly as displayed, not normalized to a presumed 64 GB allocation. The 100-device license is capacity, not the number of managed devices. This is a separate manager context from the later 32-vCPU/128-GB logging expansion.

**Sources:** D0271, D0306 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

