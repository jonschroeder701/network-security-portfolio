# Two-site OOBM design and migration — implementation and validation

[Design](engineering-design.md) · [Project overview](README.md) · [CLI reference](operational-checks.cli.txt)

**Reconstructed runbook.** Use only for review or an authorized isolated lab. No actual production window, configuration or test log is reproduced. Every suggested check must be verified for the installed release and approved operating context. Expected results are not observed results.

| Stage | Execution intent | Evidence or gate |
| --- | --- | --- |
| G0 | Approve LLD, cable matrix, optics, power feeds, peer reachability and recovery access | Exact physical plan and independent console available |
| G1 | Stage vPC, LACP, HA, VLANs, routing and policy away from live gateway ownership | Peer and link consistency; no unintended production gateway advertisement |
| G2 | Validate DNS, NTP, directory access, monitoring and logging dependencies | Both tiers and recovery path have a baseline |
| G3 | Transfer gateway ownership in approved site window; avoid simultaneous duplicate IPs | Verify ARP and OSPF routes; planned management target 15 minutes |
| G4 | Validate representative management access from permitted origins and deny from unapproved origins | Source target for route convergence is one minute or less |
| G5 | Exercise individually approved firewall, core, uplink, Internet/DCI and access-link failures | Record each failure separately; session survival is a requirement |
| G6 | Handoff and evaluate next site | Roll back at approved 30-minute loss-of-management threshold or earlier critical safety condition |

Rollback: withdraw the new gateway path, restore the original approved gateway attachment/advertisements and validate management access before restoring normal change activity. Exact commands and timing depend on the final reviewed LLD.
