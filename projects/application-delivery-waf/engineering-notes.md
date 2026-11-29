# Separating a WAF decision from a backend response

[Project overview and high-level diagram](README.md) · [Results from the original work](validation.md)

I worked with the application owners on URL formatting, response-code expectations and request-size requirements. A WAF reject, an unhealthy pool and a legitimate application error can all look like an unavailable service from the client. The useful evidence is the last component that handled the request, plus whether the backend actually saw it.

![Separating a WAF decision from a backend response — illustrative low-level view](detail.svg)

[Editable diagram](detail.dot) · [virtual-service-intent.yaml](<virtual-service-intent.yaml>)

## How to read the example

[Worked transaction review: health probe versus client request](transaction-review.md)

Read the example as an agreement between the network and application owners. The health URI and success code are fictional. No request-size limit or response-code exception is supplied: each needs a real application requirement and a scoped review.

## Diagnostic decisions

These are reconstructed review scenarios. The original reported outcomes are in [validation.md](validation.md).

| Symptom or observation | Check that distinguishes the causes | Decision |
| --- | --- | --- |
| Name resolves, request never reaches listener | Compare the returned virtual address with the intended listener; inspect routing and firewall disposition. | DNS success is not proof of transport or TLS success. |
| WAF reports rejection | Correlate the event with the failing request; check URL formatting and the expected application contract with its owner. | Prefer correcting a malformed client request to broadening the service policy. |
| Pool monitor is healthy but application fails | Compare monitor path/expected code with the actual request and its response. | Treat health and transaction correctness as separate acceptance gates. |

**Provenance:** This design view and companion example were created for the portfolio. The roles and decisions come from the project account; example values are synthetic and the sample was not deployed or replayed against the original environment.
