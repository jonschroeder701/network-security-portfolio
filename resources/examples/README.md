# New synthetic offline examples

[Portfolio](../../README.md) · [Addressing](../../docs/ADDRESSING.md) · [Validation results](../../docs/VALIDATION.md)

These examples were created for this repository. They demonstrate documentation/data-validation techniques and are not original production artifacts or proof of historical Python authorship. They contain no live API calls or device-deployment automation.

| Example | Related projects | Purpose |
|---|---|---|
| [Network intent](network-intent.json) | P20, P21, P22 | Valid subnet/host relationships; six platform roles and four storage/application roles |
| [PAC](proxy/README.md) | P05 | Corporate proxy precedence and scoped local exceptions |
| [Egress JSON/parser](egress/README.md) | P08 | Select active egress without mixing address categories |
| [HTTP requests](http/requests.http) | P07 | Contrast malformed and encoded query examples; do not send to production |
| [Merge plan](merge-plan/plan.json) | P14 | Category dependency order and complete synthetic scope coverage |
| [Log samples](log-rate/samples.json) | P28/P24 | Timestamp gaps and cumulative-counter resets |
| [Spare inventory](spares/inventory.json) | P32 | Variant-aware deficits and unknown quantities |

The runbooks in project folders describe the historical engineering method and reconstructed validation gates. These offline fixtures are separate from historical acceptance evidence.


[Shared resource index](../README.md) · [Portfolio home](../../README.md)
