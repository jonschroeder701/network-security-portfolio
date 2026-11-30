# Synthetic policy narrowing and dependency acceptance

[Engineering design](engineering-design.md) · [Offline rule reviewer](offline-rule-audit.md)

This standalone example demonstrates policy-order reasoning, not production rule changes. An inventory with one source subnet and two service roles uses fictional objects:

| Object | Fictional definition |
| --- | --- |
| client-lab | 10.63.10.0/24 |
| web-lab | 192.0.2.71/32 |
| other-lab | 192.0.2.72/32 |

| Order | Original intent | Candidate intent |
| --- | --- | --- |
| 10 | Allow lab source to both destinations on HTTPS | Allow lab source to web-lab for verified TLS application using approved inspection |
| 20 | No temporary exception | Explicit temporary legacy exception for the other destination pending owner review |
| 30 | Deny unmatched interzone traffic | Preserve deny behavior and logging |

The candidate is a conceptual policy table, not importable PAN-OS syntax. Compare effective scope and inherited rule order before changing anything. A successfully matched rule must have the expected destination, application, service, inspection and log behavior; an allowed transaction using a different rule is not evidence of pilot success.

| Probe | Intended result |
| --- | --- |
| Authorized HTTPS to web-lab | Candidate rule 10 and expected inspection |
| Other approved temporary flow | Exception rule 20; record justification |
| Unapproved destination or service | Denied |
| Legacy object retirement | No remaining references across relevant policy families |

Retain a reviewed baseline and restore the original rule ordering if a required flow regresses. This lab uses example data only; do not equate the small fixture with a production rulebase or assume a zero-hit observation authorizes deletion.
