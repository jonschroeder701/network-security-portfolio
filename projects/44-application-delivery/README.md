# IGT Application Delivery — Two Distinct Successful Initiatives

[Portfolio](../../README.md) · [Broader application/API workstream (P22)](../22-application-api-network/README.md) · [Technical F5/WAF troubleshooting narrative](../45-application-delivery-waf/README.md)

The engineer confirmed that **Agentic AP** and **BeOnPay validation** were **two separate projects at IGT** and that both succeeded. They are described separately here to prevent duplicate project counts, incorrect technical attribution, and invented acceptance results.

## 1. Agentic AP — production application delivery

**Status:** Successful application launch (engineer-confirmed).

### Responsibility
Led the network and security integration for an AI-driven accounts-payable application across two data centers. Work included coordination of application requirements and implementation of **DNS, F5 Advanced WAF, F5 LTM/load balancing, firewall policies, routing, and redundant paths**. Application owners retained responsibility for application code.

### Engineering judgment and troubleshooting
During rollout testing, correlated F5 request/support IDs and firewall evidence with actual application behavior. Examples included malformed URL requests, expected-but-unusual HTTP response codes and request/header-length limits. Distinguished client/application corrections from justified, scoped WAF rule or size-limit changes. Validated the application path with owners rather than treating an open port or HTTP error response alone as successful business access.

### Outcome and evidence limits
The production application successfully launched. The exact production topology, approved policy values, site identities, raw logs, final transaction counts and unrelated application-owner changes are not published. Any architecture illustration must be labeled reconstructed and sanitized.

## 2. BeOnPay — application validation

**Status:** Successful validation (engineer-confirmed).

BeOnPay was a **separate application-delivery/validation engagement** from Agentic AP. The engineer confirmed a successful outcome but the accessible portfolio source does **not** yet establish the exact application network diagram, individual F5/firewall/DNS changes, test matrix, date or validated transaction totals attributable specifically to BeOnPay.

Do not copy Agentic AP's WAF incidents, two-data-center topology or implementation tasks into this case without matching BeOnPay-specific evidence. Publish a sanitized technical validation worksheet if original test scope and outcomes are subsequently available.

## Shared engineering discipline, without conflating projects

For application-network troubleshooting, use ordered checkpoints—name resolution, route/NAT, firewall session, VIP/WAF rejection, backend health, HTTP response, authentication and confirmed business transaction. The existing [general F5 troubleshooting narrative](../45-application-delivery-waf/README.md) illustrates this method; it should not be interpreted as proof that a specific incident occurred in **both** Agentic AP and BeOnPay.

The [P22 workstream](../22-application-api-network/README.md) contains additional QA/UAT/production API and WAF evidence with historical follow-up status. Do not automatically assign every P22 statistic or later change to one of the named applications without an explicit evidence crosswalk.

## Engineering deep dive

[Detailed architecture and LLD decisions](engineering-design.md) · [Implementation and acceptance runbook](engineering-runbook.md) · [Read-only CLI reference](operational-checks.cli.txt)
