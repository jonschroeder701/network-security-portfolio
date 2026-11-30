# PA-3440 two-data-center refresh — implementation and validation

[Design](engineering-design.md) · [Project overview](README.md) · [CLI reference](operational-checks.cli.txt)

**Reconstructed runbook.** Use only for review or an authorized isolated lab. No actual production window, configuration or test log is reproduced. Every suggested check must be verified for the installed release and approved operating context. Expected results are not observed results.

| Gate | Evidence to capture | Decision |
| --- | --- | --- |
| G0 baseline | HA role/sync, interface counters, aggregate state, route neighbors, VPN SAs, business probes, console recovery | No baseline or rollback access: no cutover |
| G1 staged replacement | Compare local/pushed config, management reachability, media mapping, link-monitor references | Do not connect unqualified production path |
| G2 transfer | Approved remote-hands checklist, retained active service path, controlled attachment changes | Unexpected HA/route behavior: stop |
| G3 validate | Repeat baseline checks; compare neighbor/ARP behavior, VPN and actual application transactions | Unexplained critical loss: restore original path |
| G4 redundancy | Verify both members, then controlled failover only under approved window | No next pair/site until redundancy acceptance |
| G5 close | Retain timing, results, exception ownership and rollback availability | Do not equate configuration success with service success |

Rollback: isolate the replacement path before reattaching the old path; restore approved original cabling and HA ownership, then recheck routing and applications. Never improvise HA state changes in a public runbook.

Historical outcome: both site refreshes were confirmed zero downtime. Exact per-pair stopwatch data and final physical map are not published.
