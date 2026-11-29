# P32 — Two-site strategic spare inventory and order planning

**Status as of October 18, 2026:** Data-center inventories complete; separate order open.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Improve hardware readiness with variant-aware inventory and transparent unknown-versus-zero handling.

## My contribution

Completed two data-center spare inventories, reconciled part labels/revisions and developed an inventory/order-planning structure with separate sites and a stock guide.

## Supported outcome

Both data-center inventories were reported complete by October 14. Lab inventory and requested needs were incomplete; the separate strategic-spares order was not confirmed approved, placed or received.

## Engineering details

- One site has 169 physical items across 34 entries, including seven QSFP-to-SFP+ adapters. These are not 169 appliances or totals for both sites.
- Track vendor/part/revision, connector, speed, length/color, on-hand, reserved, incoming, target, count date and notes.
- Similar optic speeds do not establish interchangeability or qualification.
- Unknown quantities remain blank; candidate rows are not proof of deployment.
- Do not multiply a cable-family target across every color/length variant. OOBM accessory allowance and its submitted requisition belong to P04.

## Remaining evidence

Need lab completion, confirmed part labels, approved target policy and actual order/receipt reconciliation. No savings or repair-time reduction is measured.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 0 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
