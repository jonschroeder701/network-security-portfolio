# P15 — Authentication Checkpoints

The source separates HTTPS trust, identity metadata, reply URLs, tunnel formation and application access. Successful fallback does not establish completion of the deferred target-tenant migration.

```mermaid
flowchart TD
CLIENT["GlobalProtect client"] --> TLS["Portal TLS and certificate"]
TLS --> IDP["Tenant and SAML metadata"]
IDP --> ACS["Portal and gateway reply URLs"]
ACS --> AUTH["Authentication accepted"]
AUTH --> TUNNEL["Tunnel establishment and routes"]
TUNNEL --> APP["Authorized application test"]
IDP -. "Deferred target dependency" .-> FALL["Working prior-tenant fallback"]
```

## Viewable diagram

![authentication checkpoints diagram](authentication-checkpoints.svg)

[Editable Graphviz source](authentication-checkpoints.dot) · [Mermaid source](authentication-checkpoints.mmd)
