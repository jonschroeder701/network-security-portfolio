# Enterprise firewall governance — implementation and validation

[Design](engineering-design.md) · [Project overview](README.md) · [CLI reference](operational-checks.cli.txt)

**Reconstructed runbook.** Use only for review or an authorized isolated lab. No actual production window, configuration or test log is reproduced. Every suggested check must be verified for the installed release and approved operating context. Expected results are not observed results.

| Phase | Gate |
| --- | --- |
| Baseline | Snapshot rule order, scope, usage and counter history |
| Review | Categorize risks without automatically treating a broad match as invalid |
| Owner approval | Confirm business requirement, exceptions and change authorization |
| Stage | Compare effective candidate before committing |
| Validate | Check allowed and denied representative flows, inspection and logging |
| Monitor | Retain rollback during agreed review period |
| Report | Report reviewed, edited, disabled and deleted as distinct metrics; never double-count the nested subset |

No universal deletion threshold, exact overall deletion count, or security-effectiveness percentage is asserted.
