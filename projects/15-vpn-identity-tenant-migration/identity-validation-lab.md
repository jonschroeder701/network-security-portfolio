# Layered remote access validation — independent exercise

[Engineering design](engineering-design.md) · [Diagnostic checks](operational-checks.cli.txt)

This fictional test plan does not require a live Entra tenant, collect authentication assertions, or claim execution. The purpose is to determine the first failed boundary instead of treating every remote-access symptom as a SAML problem.

| Test identity or condition | Transport | Authentication | Authorization | Application | Expected action |
| --- | --- | --- | --- | --- | --- |
| DNS name unresolved | Fail | Not tested | Not tested | Not tested | Inspect resolver/split DNS |
| Server trust invalid | TCP may pass | Blocked | Not tested | Not tested | Correct approved trust; do not bypass validation |
| Correct login, missing authorized group | Pass | Pass | Denied | Not tested | Review assignment and directory sync |
| Authorized identity, tunnel route absent | Pass | Pass | Pass | Fail | Verify route, DNS and security rule |
| Authorized test transaction | Pass | Pass | Pass | Pass | Record independent functional acceptance |

## Synthetic evidence format

Record a test ID, UTC timestamp, test role, first failed layer, sanitized error category and outcome. Record expected versus observed independently. A successful portal login is not a gateway or application acceptance test. Never store real identity assertions, cookies, session IDs or tokens in a public repository.

## Decision and rollback

Keep a tested recovery access path. Compare current and candidate IdP trust, entity/return URI, assigned group and gateway configuration under authorized controls. If an approved pilot fails, stop widening the population. Restore the reviewed fallback configuration if the change owner approves; verify that the previous service path works through a fresh session.

This is a worksheet for an isolated exercise; final observed results are not provided.
