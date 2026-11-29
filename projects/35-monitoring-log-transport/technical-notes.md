# P35 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Mixed implementation and requested work. 27 records are tagged. An earlier UDP-session clear restored matching/forwarding; the separate October 2026 TCP 5014 loss incident remains open in P24.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P35 — Monitoring, log transport and F5 application-delivery integration

The new evidence broadens the inventory beyond Panorama log storage. The user authored coordinated F5/Panorama integration plans for a Cribl ingest service: a virtual server, three-member pool, source-to-VIP and VIP-to-worker firewall access, object/DNS naming alignment, and staged testing followed by App-ID refinement. An initial TCP 5032 request was followed by a coordinated correction to UDP 5032. That 2025 service is distinct from the October 2026 TCP 5014 loss investigation. A prior successful UDP-session-clear episode cannot close the later TCP investigation.

Cribl leader/distribution work includes HTTPS/443 and port 4200, tracing across two Palo Alto virtual systems, lower-environment staging, testing, and consolidation if observed traffic justified a shared SSL service treatment. Additional work includes FortiAnalyzer syslog through a Barracuda hub, five-site Loggly updates, Azure AKS-to-Loggly access, Fluentd-to-Elasticsearch on TCP 9200, and Cribl-to-Wiz connectivity for security alerting.

The Wavefront-to-Grafana network integration included regional on-premises networks and four Azure source networks. Requested TCP services included 8125, 9100, 10250, 8080, 9153, 443 and 9182. Prometheus cross-cluster access required path discovery between on-premises Kubernetes and an Azure operations cluster, with ports still TBD in that particular request. Neither record proves the user deployed the monitoring applications or authored dashboards.

F5-related requests also included enabling Insert X-Forwarded-For in HTTP profiles across QA/integration WAF and LTM services at two data centers, configuring a validation URL to reach the alternate data center, and distinguishing VIP listeners from backend URI routing for Kong. The purpose of X-Forwarded-For was retaining original client identity at the HTTP layer; a request does not establish the final trust configuration or application consumption of the header.
