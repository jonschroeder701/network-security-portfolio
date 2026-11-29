# GlobalProtect identity migration — implementation and validation

[Design](engineering-design.md) · [Project overview](README.md) · [CLI reference](operational-checks.cli.txt)

**Reconstructed runbook.** Use only for review or an authorized isolated lab. No actual production window, configuration or test log is reproduced. Every suggested check must be verified for the installed release and approved operating context. Expected results are not observed results.

| Stage | Test | Gate |
| --- | --- | --- |
| Baseline | Verify original tenant portal, gateway and representative authorized application | Keep approved fallback and recovery access |
| Identity readiness | Coordinate synchronization, application assignment, certificate and redirect/ACS review | No tenant switch if required groups are missing |
| Pilot | Validate endpoint pre-login, SAML assertion return and gateway login separately | Stop at first failing layer |
| Tunnel | Verify assigned IP, routes, DNS and representative applications | No broad rollout on portal-only success |
| Negative tests | Non-member access and intended deny behavior | No unauthorized group access |
| Cutover | Migrate approved scope and monitor failures | Restore approved original-tenant configuration if required |
| Close | Capture independent per-VPN acceptance and record exceptions | Final completion confirmed; exact per-user metrics not asserted |

This is a reconstructed acceptance procedure, not the original change log.
