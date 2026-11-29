# Bindings that must agree during a tenant cutover

[Project overview and high-level diagram](README.md) · [Results from the original work](validation.md)

Four VPN services were in scope. Infrastructure owned the new tenant and supplied metadata and certificates; my change surface was the firewall configuration. For each service, the identity-provider reference, signing trust and selected authentication profile had to agree. Transport trust and SAML assertion trust are separate checks. Keeping the previous references available made a reversible change possible.

![Bindings that must agree during a tenant cutover — illustrative low-level view](detail.svg)

[Editable diagram](detail.dot) · [profile-bindings.yaml](<profile-bindings.yaml>)

## How to read the example

Read the bindings from metadata to authentication selection. The previous profile remains separately named, so changing the active selection need not destroy the previous trust configuration. The YAML expresses that relationship, not vendor import syntax.

## Diagnostic decisions

These are reconstructed review scenarios. The original reported outcomes are in [validation.md](validation.md).

| Symptom or observation | Check that distinguishes the causes | Decision |
| --- | --- | --- |
| TLS works, sign-in does not | Inspect the selected IdP/profile and signing trust; keep transport certificates separate. | Resolve the trust mismatch before treating a gateway or routing change as a fix. |
| Sign-in works, tunnel does not | Verify gateway authentication/profile selection and client tunnel state. | Portal sign-in alone does not pass the migration. |
| Tunnel works, protected resource does not | Check client route and protected-resource reachability with a fresh session. | Retest after restoring prior selections if the service cannot be accepted. |

**Provenance:** This design view and companion example were created for the portfolio. The roles and decisions come from the project account; example values are synthetic and the sample was not deployed or replayed against the original environment.
