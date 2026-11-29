# Turning an observed session into a bounded rule

[Project overview and high-level diagram](README.md) · [Results from the original work](validation.md)

The original work began without a reliable inter-property voice map. I used firewall logs to reconstruct conversations, documented the required flows, and implemented policies. The evidence supports three properties; it does not establish a full mesh, particular voice protocol, or ownership of call control. This low-level view therefore follows one representative observation rather than inventing physical links.

![Turning an observed session into a bounded rule — illustrative low-level view](detail.svg)

[Editable diagram](detail.dot) · [flow-review.csv](<flow-review.csv>)

## How to read the example

Compare the first candidate row with the two held rows. None of these rows is a real call trace. A positive observation can justify review of one direction and service; missing evidence cannot justify allowing an entire subnet or a broad voice port range.

## Diagnostic decisions

These are reconstructed review scenarios. The original reported outcomes are in [validation.md](validation.md).

| Symptom or observation | Check that distinguishes the causes | Decision |
| --- | --- | --- |
| Source and destination appear in a log | Identify direction, zones, service and disposition for that specific conversation. | Do not infer a reverse initiation requirement from response traffic. |
| Two properties communicate | Map that observed dependency; keep the third property's flows separately documented. | One working pair does not prove a mesh. |
| Firewall rule permits traffic | Collect a new flow and have an owner test the intended call behavior. | Permitted sessions alone do not prove audio quality; no MOS or loss figures are claimed. |

**Provenance:** This design view and companion example were created for the portfolio. The roles and decisions come from the project account; example values are synthetic and the sample was not deployed or replayed against the original environment.
