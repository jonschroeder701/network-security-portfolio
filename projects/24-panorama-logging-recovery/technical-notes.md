# P24 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Expansion/recovery completed; TCP loss investigation open. The final 32-vCPU/128-GB configuration with a 224-GB system disk and eight 2-TB log disks recovered healthy collection. Commercial endpoint correction restored Mobile User, Explicit Proxy and HIP logs. The October TCP forwarding-drop incident remains unresolved.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P24 — Panorama logging expansion, recovery and remaining forwarding issues

### Scope, personal work and capacity design

The user worked on Panorama compute and log-storage sizing, retention measurement, VM recovery, Prisma cloud-log retrieval and downstream forwarding diagnostics. Keep these as related workstreams with separate outcomes. The implemented VM configuration was 32 vCPUs, 128 GB RAM, a 224 GB system disk and eight 2 TB log disks. The eight logging disks represent 16 TB nominal capacity, not 16 TB of guaranteed usable storage. A separate design for dedicated collectors, redundancy across two data centers and a 30-day local retention goal remained under evaluation.

The earlier failed system-disk enlargement to 2 TB left the VM unable to boot normally. The user restored a VMDK from approximately 24 hours earlier and synchronized the primary Panorama from the standby before continuing with the revised storage arrangement. This synchronization step is additional recovery detail. Do not present the failed system-disk resize as the successful final configuration. The final 224 GB system-disk/eight-log-disk layout and recovered collector health are the supported outcome.

Recorded operational observations included approximately 12.54 TB total space and 602.12 GB free in a source snapshot, 18,507 average incoming logs per second in another recorded observation, and category-specific retention rather than one uniform retention value. These are historical samples, not vendor capacity specifications. Retained history later improved from approximately two days to seven days. The 30-day target was not yet demonstrated. A September design discussion recorded approximately 9.3 ms inter-data-center latency; this is an observed design input, not a guaranteed latency SLA.

### Cloud-log failure and recovery

The user investigated a discrepancy between HIP Match records retained in Strata Logging Service and records retrieved into Panorama. The managed Prisma Access service was reported at 6.1.0; the Cloud Services plugin was 6.2.0-h2. An October change recorded a proposed downgrade to 6.1.0-h2 on both managers. Subsequent conversation evidence is more specific about the result: the downgrade did not restore the expected logging and caused a commit error involving the Explicit Proxy `large-trusted-source` element. Restoring 6.2.0-h2 restored successful commits.

The later successful correction was an LCAAS endpoint change from a government-cloud endpoint to the commercial endpoint appropriate to the environment. Mobile User, Explicit Proxy and HIP log visibility returned, and Strata Logging Service status became fully green. Some diagnostic fetch/show commands continued to fail after visible log recovery. This is why diagnostic-command output, collector health, log ingestion and downstream delivery must remain separately tracked.

HIP-count comparisons included 765 records over eight days versus 8,052 over seven days. The unequal windows do not support an exact equal-period percentage reduction. The conversation's approximate 90% concern describes the investigation, not a normalized measurement or a final recovery percentage. Possible changes in log generation associated with always-on access or fewer GlobalProtect logins were hypotheses, not an established cause.

### 15 October forwarding investigation — additional verified detail

The observed path was Panorama → an F5 virtual service → Cribl workers → Splunk. Forwarding used TCP BSD syslog on destination port 5014. The user inspected sender counters, F5 connection distribution, Cribl observations and VMware network settings. PAN-OS 11.2.12 was recorded in this troubleshooting context.

- The complete queue observation is now available: the syslog queue increased from **16,344 to 16,384**. This supersedes the earlier inventory statement that the value was truncated after `16,`.
- Over an approximately 60-second interval, sent records increased by 448,991 and dropped records by 2,521,016: approximately 7,483 sent/second and 42,017 dropped/second for that interval. These are interval estimates, not sustained daily rates.
- A separate counter snapshot showed 1,805,959,656 cumulative dropped records and 1,212,422,997 cumulative sent records. Counter start time/reset history is not established; do not label these as losses during the resize or one day.
- The F5 pool contained **three healthy Cribl workers**. The two observed Panorama TCP connections reached two of those workers. The earlier wording about two workers described observed connections, not total pool size.
- Cribl TCP load balancing was reported off. Cribl showed no drops from its own perspective, which does not establish that every record sent upstream reached Cribl.
- The VM had two VMXNET3 network adapters, no configured traffic shaping in the inspected setting, and an approximately 30.6 Mbps transmit observation. This snapshot does not establish an end-to-end throughput ceiling or prove a VM-network bottleneck.
- Collector forwarding settings were compared with another data center, and the Strata Logging Service forwarding view did not show the alternative forwarding configuration being sought.

**Outcome:** the endpoint correction restored cloud-log visibility; the separate high-drop TCP forwarding investigation remained open at the latest evidence. No final F5/Cribl/Panorama root cause, remedial change or post-fix acceptance was found. Do not merge an earlier successful UDP-session-clear episode into this TCP incident.

### Planned retention-quota follow-up

An October 15 notification records a change with October 21 in its title to adjust summary-log allocation from 30% to 20% and detailed-log allocation from 60% to 70%. The user was the change creator and received the implementation task. October 21 was future relative to this review. Preserve this as an approved/assigned planned follow-up, not an implemented improvement or proof of meeting the retention target. The unmentioned remaining allocation is not inferred.

### Sanitized diagnostic topology

```mermaid
flowchart TD
    S["Strata Logging Service"] --> P["Panorama"]
    D["Data center firewalls"] --> P
    P -->|"TCP syslog 5014"| F["F5 virtual service"]
    F -->|"Observed connection"| W1["Cribl worker A"]
    F -->|"Observed connection"| W2["Cribl worker B"]
    F -. "Healthy pool member" .-> W3["Cribl worker C"]
    W1 --> L["Splunk"]
    W2 --> L
    W3 --> L
```

This is a logical relationship diagram, not a recovered production configuration. It does not assert equal traffic distribution, a failed worker or a proven cause of loss. No network addresses are needed to preserve the diagnostic relationship.

## October 21 hardware, software and date additions

### VD001 — Panorama Enterprise DLP plugin

**Recorded detail:** 5.0.4

**Date/context:** 2026-10-08 08:50:19; 2026-10-14 08:54:36 and 09:16:34 (device clock; timezone not supplied in these lines)

Explicit dlp: dlp-5.0.4 in show-system output. This establishes a plugin observation, not PAN-OS 5.0.4 or a completed DLP/CASB rollout. It does not retroactively identify the ambiguous 5.0.4 reference in a separate meeting.

**Sources:** D0097, D0064, D0065 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD002 — Panorama runtime and logging database

**Recorded detail:** PAN-OS 11.2.12; logdb-version 11.2.5

**Date/context:** 2026-10-08 and 2026-10-14

Runtime software and log-database schema are separate fields. The log database value is not another firewall release.

**Sources:** D0097, D0064, D0065 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD003 — Panorama installed plugin inventory

**Recorded detail:** vmware_vcenter 2.1.0; cloudconnector 3.0.3; vm_series 5.1.13; kubernetes 3.0.1

**Date/context:** 2026-10-08 and 2026-10-14

Installed-plugin observations in logging diagnostics. They do not establish separate deployment accomplishments or the versions of the external VMware/Kubernetes environments.

**Sources:** D0097, D0064, D0065 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD004 — Cloud Services plugin downgrade checks

**Recorded detail:** 6.2.0-h2 before; 6.1.0-h2 after

**Date/context:** 2026-10-14 08:54:36 before; 09:16:34 after (device clock)

Exact precheck/postcheck clock anchors supplement the broader October troubleshooting chronology. Later restoration to 6.2.0-h2 and recovery remain recorded in the main inventory.

**Sources:** D0064, D0065 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

### VD028 — Prisma cloud service and active client setting

**Recorded detail:** Prisma Access 6.1.0; service PAN-OS 11.2.7; active GlobalProtect App 6.3.3-1121; Applications & Threat content 9157-10279

**Date/context:** 2026-10-13 screenshot filename

Visually verified service-configuration page. These cloud-side fields are separate from Panorama 11.2.12 and from the historical endpoint client 6.2.7-1047. An active app setting is not proof that every endpoint had installed that build.

**Sources:** D0070 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

