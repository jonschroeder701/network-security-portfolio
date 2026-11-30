# Dependency-aware policy cleanup — implementation and validation

[Design](engineering-design.md) · [Project overview](README.md) · [CLI reference](operational-checks.cli.txt)

**Reconstructed runbook.** Use only for review or an authorized isolated lab. No actual production window, configuration or test log is reproduced. Every suggested check must be verified for the installed release and approved operating context. Expected results are not observed results.

| Gate | Review | Stop condition |
| --- | --- | --- |
| Scope | Determine shared/device-group ownership and policy type | Unclear target or inherited scope |
| Collect | Record effective policy, hit-counter date, business owner and known exceptions | Counter history or source snapshot unavailable |
| Plan | Resolve definition/group/policy references; distinguish merge and replace semantics | Dangling reference, scope widening or conflicting definitions |
| Candidate | Compare expected delta and validate candidate | Unexpected rule order or inspection reduction |
| Deploy | Authorized scope only; check commit and push independently | Failed job or unintended firewall scope |
| Monitor | Review actual traffic and owner confirmation before retirement | Critical transaction failure or unexplained deny |
| Retire | Disable candidate only with approval; review again after documented window | Counter reset or evidence gaps invalidate automatic action |

The project records describe staged no-hit retirement windows; they are not universal vendor recommendations.
