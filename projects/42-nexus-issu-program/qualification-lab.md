# Redundant switch maintenance qualification — independent lab

[Case study](README.md) · [Editable diagram](qualification-lab.mmd) · [Fixture](pair-fixture.json) · [Offline readiness checker](check-readiness.py)

This newly authored exercise tests the difference between a baseline exception, a new regression and permission to start a maintenance window. It contains no actual device inventory or new historical upgrade claim. Refer to vendor-supported platform/release documentation before any real upgrade; the checker cannot certify ISSU.

```mermaid
flowchart TD
INV["Platform and image eligibility review"] --> CON["Independent console and recovery image"]
CON --> PEER["Peer-link and keepalive checks"]
PEER --> BASE["Baseline channels, STP and routes"]
BASE --> IMP["Installer impact and feature compatibility"]
IMP --> GATE["Human change approval"]
GATE --> ONE["First-peer maintenance"]
ONE --> SERVICE["Recheck intended service paths"]
SERVICE --> TWO["Second-peer decision"]
SERVICE -. "New regression: stop" .-> HOLD["Restore approved healthy path"]
TWO --> POST["Final pair and owner acceptance"]
```

## Decision record

Do not infer nondisruptive eligibility from a command name, redundant topology or software version alone. The installer, exact hardware and software path, boot mode and feature state must agree. A working peer link does not establish a working independent keepalive path. Validate source address, destination address, routing context and bidirectional reachability before any disruptive maintenance.

| Condition | Evidence to collect | Decision |
| --- | --- | --- |
| Image and recovery | Platform-specific compatibility, hash, storage, rollback image, console | Hold if any unknown |
| Peer link | Operational state and consistency on each peer | Hold on failure |
| Keepalive | Reciprocal endpoints and runtime reachability in intended VRF | Hold even if forwarding appears healthy |
| Service baseline | Active/inactive channel IDs, STP, routes and functional checks | Record known-down state and investigate new regressions |
| Install impact | Exact platform-supported method and actual impact output | Disruptive maintenance requires distinct approved plan |

## Run the offline exercise

```bash
python projects/42-nexus-issu-program/check-readiness.py projects/42-nexus-issu-program/pair-fixture.json
python -m unittest discover -s tests -v
```

The input includes a channel that was already down at baseline, plus a separate channel that newly fails in the candidate snapshot. The expected result is HOLD because the new failure and missing keepalive readiness are not covered by the baseline. The report distinguishes both. A passing model means only that supplied synthetic flags met the worksheet; a person must still validate and approve the real change.

## Operator worksheet

1. Record exact hardware PID, actual running and boot image, boot mode, free space and verified image hash.
2. Check both peers, independent recovery and service baseline. Save the evidence with timestamps; do not mark missing checks as successful.
3. Compare install-impact output against the approved method. If it is disruptive, stop the nondisruptive workflow and obtain revised approval.
4. After first peer, compare previously operational channels, routes and functional tests. Stop on unexplained new failures; use the approved recovery plan. Do not proceed merely because the device boots.
5. Only after pair-wide service acceptance, consider the next peer. Record final running and boot state plus all outstanding hardware alerts.

No upgrade was executed by this example.
