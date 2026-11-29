# Supporting operations and training

[Project index](../projects/README.md)

## Incident cross-reference

| Original case | Latest supported interpretation | Related project |
|---|---|---|
| I01 GlobalProtect SAML certificate validation | Historical troubleshooting/workaround; not a recommendation to disable trust validation | P15, P36 |
| I02 browser certificate error | Later DNS/decryption/certificate-profile corrections support recovery | P05 |
| I03 WAN DHCP / switch configuration | Later FortiGate DHCP and FortiSwitch work has successful confirmations | P23, P34 |
| I04 FortiManager DNS purge preview | Review/installation risk documented; final specific closure not supplied | P10 |
| I05 SAML reference / install verification | Separate reference/retrieve/install incident; blanket closure not established | P10, P36 |
| I06 missing split-tunnel object | Later reference correction and successful migration | P02 |
| I07 disabled manager pushes | Later correction and successful migration/push | P02 |
| I08 administrator policy navigation | Role/context investigation; complete final role configuration not supplied | P36 |
| I09 template variables | Later corrections support migration success | P02 |
| I10 stale pushed policy | Scope/HA/virtual-system troubleshooting; do not infer every local incident closed | P02, P41 |
| I11 Azure Portal through browser | Later internal-DNS, PAC and decryption corrections | P05 |
| I12 Apache authentication | SCM HTTP-auth setting restored access | P05 |
| I13 host/tenant management mismatch | Host/tenant layers reconciled in broader completed phase | P03 |
| I14 F5 both ACTIVE | Trust rebuild and HA restoration later confirmed | P03 |
| I15 F5OS SSH versus GUI AAA | Attributes/routing corrected; distinguish later platform upgrade failures | P03, P12 |
| I16 missing Security tab | Module activation restored UI; certificate-chain issue separately resolved | P07, P12 |
| I17 unhealthy pool monitor | Monitor, VIP traffic and server reset evaluated separately; final application fix missing | P35 |
| I18 remote-support access | Different cases had network fixes or application-owner handoff; no universal cause | P34 |
| I19 September 2025 Layer 2 trace | Evidence collection only; no final closure | P29 |

## Additional routing cases

The OSPF ExStart/DCI case was later resolved by matching DCI interface MTU to the core's jumbo MTU. It is distinct from I19. A public diagnostic method checks interface/path MTU, adjacency state and resulting routes; it does not prescribe an arbitrary MTU for an unexamined environment.

Enterprise DMVPN/EIGRP/OSPF work included scoped redistribution, floating statics and approximately 50 successful prefix-list/route-map attachments. Later direct confirmation reports successful routing work and a BGP soft reset without outages. The intermediate 36-of-40 site snapshot is not a separate set of completed sites. Sender-side administrative distance is not a transmitted route attribute; document actual receiving-route selection and next-hop behavior rather than claiming a sender setting automatically controls every spoke.

AWS routing repair involved three distinct findings: unwanted imported routes, return-path asymmetry and a stale static route preventing selection of the intended BGP route. The archive reports resolution and a later application test. These do not establish ownership of the entire AWS environment.

## Training completed versus training delivered

P27 is personally developed/delivered Palo Alto training. P17 is a personally built application lab and delivered class with some coauthored material. The following are completed internal training/exposure, not certifications or proof of independent implementation of every demonstrated feature:

| Training | Supported scope |
|---|---|
| Azure routing and Ansible introduction | Effective routes, gateway/prefix dependencies, inventories/tasks and peer-authored API/module demonstration |
| Two Ansible lessons | YAML inventory/group variables, Nexus facts, structured output and existing FortiGate/API automation |
| NetBox | Sites/racks/devices/cabling/IPAM/circuits and source-of-truth concepts; separate operational update duties are supported |
| Infoblox | DNS/DHCP/IPAM reclaim dependency review; peer-led unresolved entry remains unresolved in that session |
| Cloudflare / observability | DNS/origin steering and monitoring views; no inferred platform ownership |
| FortiSwitch / FortiClient | Training applied to two lab builds and successful scoped user onboarding |

## Prior assessment topic

The earlier portfolio included a Nexus security-baseline/CIS assessment planning topic. The supplied updated inventory does not provide a completed benchmark audit, scored results or remediation acceptance for it. It remains a possible future design/lab case, not an additional completed project. Do not publish an audit-compliance claim from an assessment template.
