# Bringing a business application through DNS, firewalls and F5

**Technical review:** [Low-level design and diagnostic decisions](engineering-notes.md) · [Configuration or evidence example](virtual-service-intent.yaml) · [Historical validation](validation.md)

Production application delivery · cross-team troubleshooting

I brought a business application's network path online across DNS, routing, firewalls and F5. With the application owners I worked through malformed URLs, acceptable response codes and WAF request-size requirements. This case describes my network and delivery responsibilities; the application team owned its code.

## The engineering decision

A request that fails at the WAF presents differently from one that reaches the application and returns an unexpected status. I separated name resolution and forwarding from request validation, then discussed the expected application behavior with the people who owned it.

![Conceptual request path and ownership boundary. DNS supplies an answer to the client; it does not forward the application payload.](architecture.svg)

*Conceptual request path and ownership boundary. DNS supplies an answer to the client; it does not forward the application payload.* This diagram reconstructs the relationship using generic labels.

## What I did

**Deliver the path.** I put the DNS, routing, firewall and F5 pieces in place for application access. Each component had to point traffic toward the intended service.

**Interpret the rejection.** I worked with application owners on malformed URL handling. Correct request construction and changing a security control are different fixes.

**Agree on expected behavior.** I reconciled approved response codes and request-size requirements with the owners. The sources support delivery of the network path, without a claim that every later change request was closed.

[Validation notes and limits](validation.md) · [Editable diagram source](architecture.dot)

## Project identification and limits
The engineer confirmed that IGT's Agentic AP application delivery and BeOnPay validation were **separate and both successful**. This cross-platform troubleshooting narrative demonstrates the DNS/firewall/F5 diagnostic method but should **not** by itself be taken as a definitive mapping of each historical WAF incident to either named application. See the [two-project overview](../44-application-delivery/README.md) and the broader [P22 evidence workstream](../22-application-api-network/README.md).
