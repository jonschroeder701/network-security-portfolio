# Application delivery contract and F5 troubleshooting exercise

[Project overview](README.md) · [Editable diagram](service-contract-lab.mmd) · [Fictional tmsh excerpt](service-contract.cli.txt)

Newly authored example, not an existing enterprise policy. It models one generic HTTPS listener, path-based pool selection and backend acceptance. No live service has been deployed for this exercise.

```mermaid
flowchart TD
C["Fictional HTTPS client"] --> D["DNS resolution"]
D --> V["Virtual service: HTTPS listener"]
V --> P["Request policy and path selection"]
P --> A["Default pool"]
P --> B["Separate API pool"]
A --> R["Backend response"]
B --> R
R --> T["Application contract validation"]
P -. "Policy denial" .-> L["Sanitized diagnostic result"]
T --> L
```

## Synthetic service matrix

| Client-side contract | Backend intent | Acceptance |
| --- | --- | --- |
| app.example.net HTTPS listener at 192.0.2.44 | Default web pool, fictional port 8080 | Valid server identity and expected response |
| Same listener, path prefix /api/ | Separate API pool, fictional port 8443 | Correct route selection and application authorization |
| Unapproved URI or method | Reject per approved application policy | Validate intended denial; no broad bypass |
| Backend unavailable | Health status and approved service response | Stop if traffic enters unintended pool |

The client-facing TLS listener and backend ports are independent; backend TLS may require separate server-side TLS configuration. The CLI is a lab excerpt for virtual/pool objects only, not a complete WAF policy or iRule. Do not infer that pool health proves business functionality.

## Validation runbook

Resolve the fictional hostname, verify certificate trust, inspect the virtual listener and pool health, then request a known test resource. Compare the expected HTTP response and authorized transaction; an authentication error can prove a response but not business success. Correlate request classification and backend selection using approved lab logs. Check both allowed and rejected flows, then confirm fallback if a pool is unhealthy. Do not weaken global security policy to resolve a single unexplained client failure.

Expected outcomes only; no production payloads or configuration exports.
