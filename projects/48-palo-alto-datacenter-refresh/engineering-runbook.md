# Independent PA-5400-family hardware refresh — implementation and validation

[Design](engineering-design.md) · [Project overview](README.md) · [CLI reference](operational-checks.cli.txt)

**Reconstructed runbook.** Use only for review or an authorized isolated lab. No actual production window, configuration or test log is reproduced. Every suggested check must be verified for the installed release and approved operating context. Expected results are not observed results.

| Gate | Test and decision |
| --- | --- |
| Baseline | Record existing HA, synchronization, interface and business-path state |
| Stage | Validate replacement configuration, management, HA and approved port matrix |
| Transfer | Coordinate the exact approved cabling sequence with remote hands; preserve a viable path |
| Validate | Recheck HA, Panorama state and representative application/service behavior |
| Rollback | If critical service cannot be restored within the approved gate, isolate replacement and restore original authorized path |
| Close | Record actual cutover timing and acceptance; zero-downtime outcome is confirmed, exact detailed results not published |

This is a standalone reconstructed runbook for the PA-5400-family case, not copied execution evidence from P01.
