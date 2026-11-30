# Panorama policy and template reconciliation — implementation and validation

[Design](engineering-design.md) · [Project overview](README.md) · [CLI reference](operational-checks.cli.txt)

**Reconstructed runbook.** Use only for review or an authorized isolated lab. No actual production window, configuration or test log is reproduced. Every suggested check must be verified for the installed release and approved operating context. Expected results are not observed results.

| Stage | Readiness / action | Acceptance / stop gate |
| --- | --- | --- |
| Inventory | Export approved candidate and running baselines; record hierarchy, template stack and HA ownership | Stop if effective policy or local overrides cannot be accounted for |
| Candidate | Resolve name collisions; build reference map; relocate objects before dependent policies | No unresolved references; verify inherited precedence |
| Validate | Validate candidate; inspect variables, split-tunnel exclusions, plugin and target membership | Stop on any unreviewed error or target mismatch |
| Deploy | Commit to Panorama, then push only authorized scopes | Confirm job success and both members synchronized |
| Test | Compare traffic logs, VPN login/tunnel, representative app and route paths | Restore approved configuration if critical service changes unexpectedly |
| Handoff | Record before/after ownership and approved exceptions | Mark accepted only with actual evidence |

Historical outcome: successful migration with zero downtime was reported. This is a reconstructed checklist, not a recovered executed change record.
