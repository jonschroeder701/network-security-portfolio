# P14 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Completed scripted cleanup within the larger firewall policy governance program. The approximately **2,000 rules reviewed** here were a **subset** of the approximately **10,000-rule program**; about half of this subset were edited and about 200 unused rules disabled. Do not add the populations. Weekly four-hour sessions describe cadence; total hours are unknown.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P14 User-developed Expedition-to-Panorama cleanup scripting

**Personal work:** The user confirms developing scripts for both Panorama cleanup environments and using the ordered scripts to return cleaned configuration from Expedition. For the second cleanup, the user completed one four-hour work session per week until finished; merge order and inclusion of every device group were the hardest parts, and scripting made the work easier.

**Problem and method:** Repeated CLI partial loads had to preserve category dependencies and scope coverage across Shared and device groups. The scripts use XML, XPath, `load config partial`, and category-specific merge/replace modes. Categories are tags, regions, addresses, address groups, applications, application groups, application filters, services, service groups, profiles, profile groups, log settings, pre-rulebase, and post-rulebase. The order puts definitions ahead of the groups and rules that use them.

**Measured source scope:** Three distinct documents contain 1,008 listed commands: 476 first-environment main, 56 first-environment VPN-focused, and 476 second-environment main. The two first-environment files are exact resubmissions and are counted once. The second-environment script has 14 categories across 33 device groups plus Shared, 374 merge entries, 102 replace entries, consistent coverage/order, and matching source/destination paths. These are command-list counts, not objects removed, firewalls changed, or successful execution totals.

**Cleanup outcome/context:** The user confirms completion and easier merges. The second cleanup's broader approximate totals remain 2,000 rules reviewed, about half security-edited, and about 200 unused rules disabled. The first-environment 132-rule sample stays separate. Earlier XML comparisons document consolidation and policy reorganization within those efforts; they are not additional script counts. No total session count, hours saved, execution runtime, or cleanup-specific zero-downtime metric is established.

**Working-session evidence:** The January session adds planning context for preserving pushed configuration locally during manager migration, separating local networking/HA from service templates, using Expedition to consolidate Shared objects, generating XML, locating XPaths, and sequencing partial imports. The user contributed tool-setup questions, documentation, and change scheduling; the lead demonstrated the workflow. The user's earlier observational experience in January does not negate later script authorship.

---

### P14 / P41 — Panorama cleanup, hosted-firewall migration and staged configuration governance

The change history supplies a much clearer sequence for the hosted-firewall migration and ensuing cleanup. A phase-one request in January 2025 anchors the cross-Panorama move. Phase two addressed duplicate objects after two firewalls were brought into the destination manager. Some requests describe thousands of duplicate objects; that is a reported problem scale, not a verified number of objects deleted. It does not replace the user's separate approximately 2,000-rule review count, and objects and rules must not be added together.

The user created recurring changes for Expedition merges, log-forwarding/security-profile standardization, removal of obsolete profiles, rule movement into tiered device groups, reassignment of firewalls to device groups, UAT rule movement, and final configuration cleanup. The earlier source scripts establish personal authorship and the importance of dependency order and complete device-group coverage. The source scripts and the service-change requests are complementary evidence of the same work, not separate sets of scripts or separate migrations.

Phase five changed emphasis from configuration reconciliation to individual-rule security. The documented no-hit process was to disable rules after 100 days without hits and mark them for deletion after another 100 days. Later requests explicitly reset rule-hit counters, so a future analysis must use the correct observation baseline. A no-hit threshold does not prove a rule was safe to remove without owner/context review, and the requested schedule does not prove every disabled rule was eventually deleted.

Further cleanup organized rules by group-by tags, staged new device groups, attached correct logging/security profiles across device groups, and separated Internet rules into post-rulebases from non-Internet rules in pre-rulebases under the team's stated convention. The stated operational problem was configuration drift and rulebase disorder that made troubleshooting and rule creation cumbersome. Another series addressed temporary broad rules that had persisted: obvious restrictions first, then traffic-log-guided refinement. These details support security engineering and process improvement; no measured time saving or incident-reduction percentage was supplied.

Physical migration work remains distinct. The user created changes for moving hosted-firewall ports to the target infrastructure tier, cleaning up TAP connections and resetting unused switch ports. Separate changes removed redundant local rules and objects that duplicated centrally pushed configuration. The user's earlier detailed account of disconnecting the old manager, making configuration local, importing to the new manager, removing template settings that belonged locally, resolving commit/push errors, merging into existing device groups/templates and deduplicating remains authoritative. P41 is a new index label for this existing physical/cross-manager work, not a new claim that a second identical migration occurred.

**Known outcome and scale:** the user's broader cleanup account records approximately 2,000 rules reviewed, about half edited to improve security, approximately 200 unused rules disabled, and weekly four-hour sessions until finished. Do not multiply these totals by the number of change windows, convert four hours per week into a total duration without a start/end range, or assign all estate-wide results to one individual change. Earlier smaller checkpoints, including manual reference work in approximately 250 of 300 rules, may overlap this total.


---

### AU01 Panorama policy hardening and object reconciliation

The user volunteered to narrow a migration rule whose source scope covered broad geographic networks. They located the required legacy firewall public-source identities, created specific objects and a group, and replaced the broad source definition. They added App-ID to dozens of service/port-based rules after recognizing that the web-service port also permitted tunneled SSH, DNS and scanning traffic.

One Internet device-group phase is reported complete with App-ID on all but a handful of rules and group tags throughout. Core work included deduplicating migration-created rules, hardening scope, replacing generic tags with application-specific tags and grouping related rules for easier review. Child-device-group NAT policy was moved toward parent pre-rules, with same-name collisions and local/Shared object visibility addressed. Temporary deny placement remained part of a staged approach.

When Expedition could not conveniently isolate locally prefixed objects, the user manually replaced references in about 250 of 300 rules at a checkpoint. PBF, decryption and NAT references remained before deleting old objects. These are rules processed, not objects deleted or completion of all 300. The separately confirmed cleanup of approximately 2,000 rules, about half modified and about 200 unused rules disabled is not an additional disjoint population to sum with this checkpoint.

### AU02 Security baselines and change discipline

The archive reports malicious/high-risk App-ID blocking and an interzone-default action change implemented in Shared policy. Later conversation confirms environment-wide deployment of an enterprise App-ID block list without outages. Earlier private/public intrazone reset/drop proposals are not all proven implemented solely by the later shared-policy statement.

The user proposed recurring checks for rule tags/placement and an application-owner review period for old policy. A proposed 90-day process is not 90 completed days or a quantified risk reduction. Naming standardization and explicit host-prefix notation improved consistency without supplying a new object count.

In a Kafka incident, the user corrected a missed approved change by cloning the VPN policy to the core scope, changing zones and replacing a port-only rule with Kafka App-ID and application-default. The requester tested successfully. A subsequent new destination was treated as new scope: the user confirmed blocks and directed the requester to the correct firewall-change request. A Jenkins destination-group/URL-filtering rule was separately implemented and only intended traffic matched, according to later confirmation.

## October 21 hardware, software and date additions

### VD019 — Panorama cached/template configuration detail versions

**Recorded detail:** 10.2.3; 11.0.0; 11.0.2; 11.0.3; 11.1.0; 11.1.2; 11.1.5; 11.1.6; 11.1.9; 11.1.12; 11.1.13; 11.1.16; 11.2.7; 11.2.10

**Date/context:** Device-state source archives; per-member snapshot timestamps not treated as a common deployment date

Archive members contain historical template/detail-version attributes. These values must not be flattened into a list of simultaneously running releases. Generic content minver attributes were excluded.

**Sources:** D0518, D0519, D0520, D0521, D0526, D0529, D0531, D0553 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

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

