# GlobalProtect identity migration — engineering design

[Project overview](README.md) · [Implementation and acceptance](engineering-runbook.md) · [CLI reference](operational-checks.cli.txt) · [Editable diagram](engineering-design.mmd)

**Artifact classification:** Reconstructed from the existing public project account. Diagram relationships and lab examples are not production exports, approved as-built drawings, or proof of execution. Where the source does not establish exact topology, values or results, the example is explicitly illustrative.

## Logical architecture

```mermaid
flowchart TD
END["GlobalProtect endpoint"] --> TLS["Portal HTTPS and certificate trust"]
TLS --> PRE["Portal pre-login"]
PRE --> SAML["SAML redirect to intended Entra tenant"]
AD["Source directory group membership"] --> SYNC["Infrastructure-owned group synchronization"]
SYNC --> ENTRA["Target Entra application and group visibility"]
ENTRA --> SAML
SAML --> ACS["Assertion return and ACS validation"]
ACS --> PORTAL["Portal authentication and client configuration"]
PORTAL --> GW["Gateway authentication and tunnel assignment"]
GW --> ROUTE["Tunnel routes, DNS and policy"]
ROUTE --> APP["Authorized business application"]
PRE -. "Transport failure is not assertion rejection" .-> CHECK["Isolate last successful checkpoint"]
ACS -. "Trust or group failure" .-> CHECK
CHECK --> FALL["Approved original-tenant fallback during migration"]
```

## Outcome and boundaries

The multi-phase migration completed after the infrastructure team resolved directory group synchronization. The temporary three-service fallback and the four-VPN cutover account are phases of the same project, not seven independent migrations. Final trust configuration and exact user totals are not published.

## Dependency and troubleshooting matrix

| Layer | Evidence | Failure distinction |
| --- | --- | --- |
| Endpoint to portal | DNS, TCP, server certificate and client pre-login | WinHTTP connection termination may precede SAML entirely |
| SAML redirection | Correct target entity and expected ACS/return path | Incorrect app registration or tenant |
| Signing trust | Valid signing cert and trusted configured issuer | Valid date alone does not prove correct trust |
| Identity group | Synchronized group membership and application assignment | Infrastructure directory dependency, not necessarily firewall policy |
| Gateway/tunnel | Gateway authentication, assigned IP and routes | Portal success alone is not tunnel success |
| Application | DNS, route, allowed firewall session and functional test | Tunnel establishment alone is not business acceptance |

Historical logs included transport/pre-login failures; do not relabel them as SAML assertion failures. The source also identifies the group synchronization dependency resolved before completion. See [technical notes](technical-notes.md).
