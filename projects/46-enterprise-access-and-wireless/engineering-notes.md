# Separating endpoint admission from radio coverage

[Project overview and high-level diagram](README.md) · [Results from the original work](validation.md)

At 30 properties my recurring ClearPass work was MAC authorization and device profiling. At six properties I also troubleshot and resolved Aruba wireless issues. The two paths below organize the evidence I would seek. They do not assert a particular enforcement service, authentication protocol, controller layout or RF design.

![Separating endpoint admission from radio coverage — illustrative low-level view](detail.svg)

[Editable diagram](detail.dot) · [endpoint-review.yaml](<endpoint-review.yaml>)

## How to read the example

Use separate admission and radio observations for the same symptom. A known-working client in the same area is a useful comparison, not a substitute for a service test on the failing endpoint.

## Diagnostic decisions

These are reconstructed review scenarios. The original reported outcomes are in [validation.md](validation.md).

| Symptom or observation | Check that distinguishes the causes | Decision |
| --- | --- | --- |
| One endpoint fails, neighbors work | Compare the observed identifier with its endpoint record and profile. | Establish authorization state before changing RF settings. |
| Several clients fail in the same area | Check AP availability, channel conditions and coverage observations. | A valid ClearPass record cannot establish that an AP is serving clients. |
| Client associates and is authorized | Test the intended service and check whether another client has the same symptoms. | Record access restoration separately from any claimed coverage gain. |

**Provenance:** This design view and companion example were created for the portfolio. The roles and decisions come from the project account; example values are synthetic and the sample was not deployed or replayed against the original environment.
