# P22 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Status boundary:** The October workstream confirms QA/UAT/production go-live and testing; of six *subsequent* inbound changes, four were successfully tested and two remained under investigation at the October checkpoint. The engineer separately confirmed in November 2026 that **Agentic AP** and **BeOnPay validation** were **two distinct successful IGT projects**. This case's historical workstream records are not automatically attributed to either project; incremental open tickets do not undo their successful foundational outcomes.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P22 — Application/API network delivery across production, QA and UAT

### Personal scope, problem and architecture

The user explicitly states that they performed all networking for this application/API-gateway project, including production and equivalent QA and UAT environments. That scope is stronger than attendance at an application meeting: it establishes personal network implementation across three lifecycle environments. It does not imply ownership of application code, database administration, identity-provider software, or the connectivity test script merely because those components appear in the evidence.

The project required an application access path through firewall policy and F5 application delivery/security layers, with API-gateway/application nodes in two data centers and connectivity to internal enterprise APIs and external SaaS/identity endpoints. The production drawing and earlier records show application delivery/WAF and load-balancing dependencies. The new report adds outbound and internal backend dependencies, while the change screenshots tie the engineer to specific production access implementation. Production, QA and UAT were built using the same overall networking pattern, according to the direct user statement; exact per-environment device counts and identical values should not be inferred.

The networking problem included more than opening a TCP port. Source identity, destination FQDN, destination port, App-ID, the requested application URL, F5 policy behavior and application-owner acceptance all affected whether a transaction succeeded. The work involved internal and Internet-facing device-group policy contexts, production source nodes in both data centers, HTTPS and application-specific service ports, WAF request constraints, certificates and backend response behavior. Public documentation should show roles and traffic relationships without exposing real DNS names or address space.

### Concrete implementation and troubleshooting responsibilities

- Implemented the application's network connectivity for all three environments, including application dependencies and firewall changes; supported go-live and subsequent additions.
- Used production change requests that distinguish source nodes, destination FQDNs, destination zones, App-ID/service and port requirements. The embedded change forms show personal assignment; they do not prove that every row was successfully tested at the moment the screenshot was captured.
- Investigated traffic against actual destination requirements. One request specified TCP 443 while the later test attempted TCP 7048 to a related business-system API. Two other failing destinations differed from the URLs in the original request. These are scope/reconciliation findings, not automatic evidence of a device fault.
- Identified an App-ID mismatch for a SaaS endpoint and added `salesforce-base` to the relevant rules. The report explicitly calls for retesting after that change; the report itself does not contain a successful retest.
- Worked with F5 response codes and packet/byte observations to determine how far requests progressed. Earlier QA evidence includes correcting a malformed HTTP request and adding a Security Log Profile to capture requests for support-ID analysis.
- Worked through application-specific WAF acceptance limits, including POST data/request length and URI formatting. Later QA corrections were reused for UAT; copied corrections do not establish that all UAT tests passed until the later explicit environment-testing update.
- Addressed certificate and application allowlist dependencies. An interim public-source allowance used during diagnosis is not evidence that a permanent broad production allowance was the desired design.
- Coordinated network troubleshooting with application owners. User-agent behavior, OAuth responses, application authorization and business operations remained separate acceptance layers.

### Four-run connectivity evidence

The supplied report contains four source-node test runs: two UAT nodes and two production nodes. Each tests six destination categories. This is 24 checks, not 24 distinct applications or 24 unique firewall rules. All reported DNS and TCP-connect stages passed. Subsequent HTTP behavior differed by destination and environment.

| Destination category | Port | UAT node A | UAT node B | Production node A | Production node B | Interpretation at this snapshot |
|---|---:|---|---|---|---|---|
| Core business-system API | 7048 | HTTP 404 | HTTP 404 | HTTP 404 | HTTP 404 | A response was received; requested resource validity and business operation were not established. |
| Microsoft OAuth endpoint | 443 | HTTP 200 | HTTP 200 | HTTP 200 | HTTP 200 | HTTP reachability; no proof of a completed authenticated application transaction. |
| Supplemental business-system API | 7048 | HTTP 404 | HTTP 404 | Timeout | Timeout | Production test port differed from the original 443 request; requires requirement reconciliation. |
| SAP API endpoint | 443 | HTTP 401 | HTTP 401 | Timeout | Timeout | UAT received an authentication-related response; production destination/request mismatch noted. |
| SAP OAuth endpoint | 443 | HTTP 401 | HTTP 401 | Timeout | Timeout | Same distinction between response reachability and authenticated functionality. |
| Salesforce endpoint | 443 | Timeout | Timeout | Timeout | Timeout | DNS and TCP passed; HTTP request timed out; App-ID addition noted and retest required. |

There are 14 HTTP responses and 10 timeouts across this captured set. Those are snapshot observations, not the project's final acceptance rate. The timeout output includes curl error 28 at approximately 10,001 milliseconds. A TCP connection followed by an HTTP timeout narrows investigation but does not, by itself, identify firewall, WAF, proxy, server or application ownership of the delay. HTTP 401/404 is useful evidence of a response and must not be described as a successful authorized business transaction.

The report explicitly excludes certificate-trust validation, authentication validation and invocation of business operations. The October 21 clarification attributes the supplied Bash validation work to the author, regardless of the account context visible in the session. The portfolio's new acceptance matrix is a reconstruction, not the historical script.

### Dates, complexity and latest outcome

Change screenshots refer to production requests dated 21 and 23 September 2026. Workflow conflict-check timestamps are 15 and 24 September; these are workflow timestamps, not deployment completion. The report file was created and modified on 30 September 2026. The later October update reports all three environments fully tested and go-live completed. Six subsequent inbound changes were then tracked: four successful, two requiring further investigation.

The defensible accomplishment is personal delivery of networking across three environments with two-data-center production dependencies, followed by layered firewall/WAF/application troubleshooting and go-live support. Do not infer load, concurrency, revenue, latency improvement, uninterrupted service or an application availability SLA from the drawing or test count.

### P22-WAF — F5 policy evolution and directly attributable tuning

### Source comparison and version precision

Both XML exports report BIG-IP version `17.1.3` in their root metadata. A separate retrieved conversation references `17.1.3.2` and a PR2 context. The XML field must not be silently expanded to the more specific patch version. These are separately sourced version observations. The first filename is dated 3 August 2026 and its policy timestamp is 3 August. The second filename is dated 14 September, but its latest policy timestamp is 26 August. Therefore the comparison is between export snapshots, with changes demonstrably present by the later policy timestamp; it is not proof that all work occurred on 14 September.

Both policies use global blocking mode. Global mode is not equivalent to every configured check being enabled for blocking. A structured, ID-based comparison is needed to distinguish policy mode, violation alarm/block flags, signature staging, entity staging and allowed-response behavior.

| Evidence | Earlier snapshot | Later snapshot | Supported observation |
|---|---:|---:|---|
| Direct violation entries | 99 | 99 | Same entry count; changed flags matter more than count. |
| Violations with alarm and block enabled | 45 | 48 | Three more violations configured to alarm and block. |
| Learn-only violations | 6 | 3 | Corresponding movement into alarm/block behavior. |
| Violations with learn/alarm/block all false | 48 | 48 | Do not describe every violation as enforced. |
| Signature IDs represented | 7,651 | 7,651 | Same ID set, not new authored signatures. |
| Signatures staged | 7,651 | 5,259 | Staging count decreased. |
| Signatures out of staging | 0 | 2,392 | Exact same 2,392 IDs changed from staged to non-staged. |
| Wildcard file-type POST-data length setting | 1,000 | 5,000 | Captured policy limit changed. |
| Wildcard file-type request-length setting | 5,000 | 10,000 | Audit entry directly attributes this setting change to the user. |

Among alarm/block-enabled violations, the earlier snapshot has 28 with learning enabled and 17 without; the later has 31 with learning enabled and 17 without. The three changed violation names are Request length exceeds defined buffer size, Illegal cookie length and Illegal header length. Their learning flags were already enabled; the later evidence adds alarm/block flags. This precision prevents confusing a learning change with an enforcement change.

### Additional observed policy changes

Eight evasion-detection settings changed from disabled to enabled: directory traversals, multiple decoding, percent-u decoding, IIS backslashes, IIS Unicode codepoints, bare-byte decoding, Apache whitespace and bad unescape. Twelve HTTP protocol checks changed from disabled to enabled: empty header value, several Content-Length headers, chunked encoding together with Content-Length, bad multipart request, bad multipart parameters, missing Host in HTTP/1.1, CRLF before the request, nonpositive Content-Length, maximum-header count of 20, bad Host header value, maximum-parameter count of 500 and multiple Host headers.

Other checks, including bad HTTP version, null characters and unparsable requests, were already enabled. The unescaped-space-in-URL check remained disabled. That last state is relevant to earlier application URI troubleshooting, but the comparison alone does not establish who made it or the full approval rationale.

Additional changes include removal of staging from the wildcard file-type entity, two wildcard HTTP/HTTPS URL entities, a parameter entity, two WebSocket entities and the allowed-modified-cookie staging setting. The URL entity timestamps point to 10 August. UTF-8 encoding was added. Selected JSON, parameter and plain-text metacharacter settings changed. Policy Builder valid-hostname behavior changed from true to false. A wildcard redirection-domain entry was removed or left empty. HTTP 504 was added to an allowed-response-code set that already contained 400, 401, 404, 407, 417 and 503.

These are configuration observations, not an automatic claim that every change strengthened security. Application compatibility, enforcement and learning have different purposes. A portfolio case should explain the particular problem, approved tolerance and verification for a chosen setting instead of asserting that all settings are universally desirable.

### Personal attribution and outcomes

The user personally owned this application's networking, and the later policy audit directly attributes the request-length setting of 10,000 to the user on 26 August 2026. Earlier weekly updates independently describe WAF troubleshooting and QA/UAT adjustments. The remaining 2,392 signature staging changes and the full collection of protocol/evasion flag changes are observed state differences without individual attribution for each edit. Do not claim the user authored 7,651 signatures, manually tuned all 2,392, or blocked a measured number of attacks.

The resulting inventory supports F5 WAF policy interpretation, application-aware tuning, XML export comparison, distinction between blocking mode and staged entities, and coordination of network and application acceptance. It does not establish a security effectiveness percentage, false-positive reduction or attack-prevention count.


---

### P22 — Additional chronology for application/API networking

The change sequence substantiates the previously user-confirmed personal ownership of networking across QA, UAT and production. It covers initial Kong QA ingress, Business Central/SAP integration, external-source allowlisting, DNS/public virtual-service dependencies, cross-data-center access, environment-specific outbound SaaS access, Azure DevOps/Jira webhooks, and monitoring egress. Individual records show differing request, assignment and approval dates; the August title on one Salesforce/Azure DevOps integration request does not make its October implementation-task assignment an August execution.

Early QA requests describe ports 8000–8005 and 9000–9005 with return dependencies including 7048 and HTTP/HTTPS. These are historical requested ports, not a publication-ready rule recommendation. A personal note required internal SAP addresses rather than public addresses. Later UAT and production requests extend the pattern across two data centers, preserve separate source-to-VIP and backend-to-business-system directions, and add Salesforce/workflow endpoints.

On September 8, 2026, the user recorded adding port 8443 and the required destination security zone for a cross-data-center UAT flow. On September 23, the user distinguished the F5 client-facing listener from backend forwarding: the VIP did not accept 8443, while URI-based forwarding to backend 8443 was possible but still needed the application owner's match criteria. This is a useful architecture/troubleshooting decision and a reason not to equate opening a firewall port with enabling an application path.

Webhook requests describe HTTPS ingress from Azure DevOps service-source ranges to IIS for JSON POST delivery, with DNS/public-service presentation and lower-environment validation dependencies. One request lists six service-source CIDRs; the original public ranges are not reproduced. The application behavior—creating corresponding work items between SaaS systems—is business context. It does not prove the user wrote that automation. Two QA ingress changes carry October 19, 2026 title dates and remain future as of this review.

**Outcome:** use the earlier direct user confirmation of complete production/QA/UAT network delivery and testing for the overall project. Preserve later open inbound/URI-routing questions and newly assigned requests as incremental work; the overall go-live does not automatically close every subsequent request.

## Relationship to the named application projects

[Agentic AP and BeOnPay case-study overview](../44-application-delivery/README.md) documents two successful, separate initiatives. **Agentic AP** included DNS, Palo Alto policies, routing, F5 Advanced WAF/LTM and two-data-center redundancy; **BeOnPay** was a separate successful validation engagement. Preserve the original P22 test and WAF observations as workstream evidence until each record is positively attributed; do not duplicate test counts between the applications or claim that all later integration requests were closed.
