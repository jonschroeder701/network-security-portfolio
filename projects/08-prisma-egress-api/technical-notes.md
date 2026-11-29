# P08 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** API execution and sample verification completed. The response contained 30 active egress addresses across 15 Explicit Proxy locations. API receipt and one browser-side address verification are confirmed; destination allowlist acceptance and final service restoration are not.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P08 Prisma Explicit Proxy egress discovery through an API

**Discussion period and evidence:** 15 July 2026. Source S20. Successful API execution, output receipt, and one browser-side verification are confirmed.

**Problem being solved:** Identify the correct public egress addresses for Prisma Browser/Explicit Proxy so a destination service could evaluate or allow the traffic. GlobalProtect and browser/proxy paths used different public egress behavior.

**Technology and execution:** Panorama-managed Prisma Access, the getPrismaAccessIP/v2 API, Windows PowerShell Invoke-RestMethod, an HTTP POST, JSON output, Explicit Proxy service selection, and browser/firewall traffic verification. The user required Windows tooling rather than Linux.

**Personal actions:** Executed the PowerShell request, encountered initial command/input errors, corrected the API-key quoting, reran the request successfully, and wrote a JSON output file. Provided that file for interpretation and verified one returned active egress address through Prisma Browser. Actual keys and addresses are excluded here.

**Data and analysis:** The returned data contained 30 active egress addresses across 15 Explicit Proxy locations, plus other address categories. The conversation distinguished active public egress from internal translation, load-balancer, and authentication-cache entries. The user requested allowlist material; submission and destination-side acceptance were not confirmed.

**Related troubleshooting:** Compared a failing browser path with a working GlobalProtect path to the same destination. Changing gateways did not resolve it. Observed incomplete App-ID, aged-out sessions, and minimal packet exchange, then confirmed internal translation followed by public egress. A destination-side connectivity/source-handling issue was considered; final access restoration was not recorded.

**Outcome boundary:** This supports hands-on API consumption, JSON result handling, and network validation. It does not establish original API-client development, an automated recurring allowlist pipeline, Postman use, or execution of all suggested parsing/export commands.
