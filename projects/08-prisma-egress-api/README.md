# P08 — Prisma Explicit Proxy egress discovery

**Status as of October 18, 2026:** API execution and sample verification completed.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Identify the active public egress addresses of Browser/Explicit Proxy independently from other Prisma address categories.

## My contribution

Executed and corrected a Windows PowerShell API request, saved its JSON response, interpreted service categories and verified one returned egress address through the browser.

## Supported outcome

The response contained 30 active egress addresses across 15 Explicit Proxy locations. API receipt and one browser-side address verification are confirmed; destination allowlist acceptance and final service restoration are not.

## Engineering details

- The original request used the getPrismaAccessIP/v2 API and Invoke-RestMethod. The API key and production output are excluded.
- Active public egress must be kept separate from internal translation, load-balancer and authentication-cache categories.
- Different GlobalProtect and browser paths can present different public source identities.
- The included normalized fixture and offline PowerShell parser are reconstructed portfolio examples, not the historical vendor schema or a recurring production pipeline.

## Remaining evidence

Need destination-side allowlist confirmation and a successful end-to-end retest to claim final restoration. No original API-client authorship is inferred.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 0 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)
