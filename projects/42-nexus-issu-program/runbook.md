# P42 — Reconstructed upgrade workflow and acceptance plan

[Overview](README.md) · [Technical notes](technical-notes.md)

This is a documentation reconstruction of the supplied implementation plan. It contains no executable installation command and no completed test record.

1. Inventory every device and redundant group: exact hardware, current image/build, boot mode, active features, topology, attachments and management recovery.
2. Qualify the exact source/target path against current vendor guidance and device impact results. Record an explicit method or exception for each group.
3. Capture baseline forwarding, vPC, route/neighbor, resource, log and application evidence; verify the surviving path has capacity.
4. Stage approved images with integrity verification and preserve off-device configuration/image recovery evidence.
5. Pilot one qualified group, serialize peers, and stop between peers for complete service validation. Never use the second upgrade to repair an unexplained first-peer failure.
6. Expand by accepted wave; retain device-level timestamps, actual runtime release, anomalies and rollback decisions.
7. Close only after application, route, HA/vPC, monitoring, authentication and configuration evidence is reconciled.

| Acceptance area | Evidence required | Actual result |
|---|---|---|
| Qualification | Exact platform/path/method approved; impact review accepted | Not recorded |
| Software | Installed target, successful installer completion, expected modules | Not recorded |
| Layer 2 | vPC, peer-link, port-channel members, trunks, consistency and endpoint reachability | Not recorded |
| Layer 3 | Expected neighbors/routes and bidirectional critical flows | Not recorded |
| Applications | Persistent and new sessions plus representative transactions | Not recorded |
| Operations | AAA, console, time, telemetry, logging and backup | Not recorded |

Stop progression for an unsupported path, degraded alternate path, lost recovery access, unexplained application loss, missing critical routes or a new device fault. The actual numeric thresholds, rollback commands and maintenance duration belong in the approved environment-specific plan.
