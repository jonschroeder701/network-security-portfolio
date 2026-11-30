# P22 — Application and API networking across QA, UAT and production

**Status as of October 18, 2026:** Go-live and environment testing confirmed; later additions open.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Deliver application/API connectivity across two data centers, firewall/WAF/LTM layers and enterprise/SaaS dependencies.

## My contribution

Personally implemented networking for production, QA and UAT; managed environment-specific traffic requirements, WAF troubleshooting, certificates/allowlists and application-owner acceptance.

## Supported outcome

The October update confirms go-live and testing of all three environments. Of six subsequent inbound changes, four tested successfully and two remained under investigation. Later URI-routing/webhook work is incremental scope.

## Engineering details

- The architecture includes Palo Alto security boundaries, F5 WAF/LTM, Kong gateways, business APIs and separate ERP paths.
- A four-node test snapshot contains 24 checks: all DNS/TCP stages passed, 14 HTTP responses and 10 timeouts. HTTP 401/404 is not authenticated business success.
- The source report excluded certificate-trust, authentication and business-operation tests; it is not the final go-live acceptance rate.
- WAF exports retain 7,651 signature IDs; 2,392 moved out of staging. These are observed state changes, not personally authored signatures.
- A dated audit attributes a request-length setting of 10,000 to the author; attribution for every other export difference is not established.
- A VIP listener and backend URI routing are different controls. An 8443 backend target does not make the client VIP accept 8443.

## Remaining evidence

Need final retests for the two inbound additions, unmatched Kong route and later webhook requests. Exact final listener/URI matches and application transactions remain useful additions.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 30 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)

[Additional engineering view](listener-and-backend.md)

## Distinct application-delivery outcomes
The engineer confirmed in November 2026 that **Agentic AP** and **BeOnPay validation** were **two separate, successfully completed IGT application-delivery initiatives**. They are not alternate names for one application or one deployment. This P22 workstream records broader cross-environment networking, F5 WAF/LTM, API connectivity, and incremental change evidence; do **not** automatically assign every recorded test count, URI/Webhook request, or WAF setting to either named application without project-specific attribution.

The [application-delivery project guide](../44-application-delivery/README.md) distinguishes the two efforts and their currently documented levels of detail. The successful foundational project outcomes do not certify closure of every independently tracked later request.

## Independent engineering exercise

[Independent application delivery contract lab](service-contract-lab.md) — fictional pool objects, routing and functional validation.
