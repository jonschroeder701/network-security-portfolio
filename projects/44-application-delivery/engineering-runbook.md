# AI application delivery and separate validation engagement — implementation and validation

[Design](engineering-design.md) · [Project overview](README.md) · [CLI reference](operational-checks.cli.txt)

**Reconstructed runbook.** Use only for review or an authorized isolated lab. No actual production window, configuration or test log is reproduced. Every suggested check must be verified for the installed release and approved operating context. Expected results are not observed results.

| Stage | Agentic AP reconstructed acceptance | BeOnPay evidence boundary |
| --- | --- | --- |
| DNS | Confirm intended response and rollback TTL | Record its actual name-resolution scope privately |
| Routing/firewall | Verify intended destination, session and return flow | Identify approved validation paths from source |
| F5 | Verify listener, pool monitor, TLS and WAF event handling where applicable | Do not assume identical F5 architecture |
| Business test | Confirm end-to-end result with application owner | Capture actual validated transaction and expected result |
| Recovery | Verify approved alternate path and rollback | Add only if applicable to BeOnPay |
| Outcome | Successful launch confirmed | Successful validation confirmed; detailed results not supplied publicly |

Diagnostic sequence: identify the last successful layer, correlate a sanitized request identifier, compare WAF rejection versus backend response, then verify the actual application contract before changing a security control. Health monitor success alone is not business success.

Do not publish raw application logs, payloads, security exceptions or customer data.
