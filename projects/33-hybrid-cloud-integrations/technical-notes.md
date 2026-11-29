# P33 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Recurring workstream; record-specific outcomes. The ledger contains 126 tagged records with varied status. Explicit examples include a PostgreSQL policy implementation on August 12, 2026 and a ServiceNow API App-ID addition; other requests are planned, canceled or awaiting acceptance.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P33 — Hybrid-cloud and application-network integrations

**Personal responsibility:** the notifications document the user creating network changes, receiving firewall changes or implementation tasks, clarifying requirements, identifying enforcement points, editing or staging policy, and coordinating application testing. The work spans on-premises networks, Azure, AWS, cloud/SaaS endpoints and regional FortiGate/Barracuda environments. Network enablement does not automatically mean the user built the application, database, cloud resource, CI pipeline or identity service connected by the policy.

The retained technical scope includes Azure Kubernetes/AKS, regional Cassandra nodes, private/container registries, Databricks-related connectivity, Azure-hosted operations networks, AWS-hosted services, cross-cloud PostgreSQL access planning, and private AWS Bedrock/AgentCore workshop access. For the workshop, the user's task was GlobalProtect DNS access to an AWS inbound resolver and HTTPS to a private endpoint; another engineer was creating the VPC. The cross-cloud Airflow/PostgreSQL work was later paused and its change canceled. A note that infrastructure had been set up does not prove that the data integration went live or that the user solely built its VPN.

Network support for automation and development platforms includes a Python application's ServiceNow API access, Jenkins build-server policies, Ansible container-image pulls and Red Hat cloud/licensing/API access. One personal note records adding `service-now-base` to an existing policy and determining that the requested TCP 80 was not needed for observed API traffic. These are useful examples of application-aware policy refinement. Python application authorship, Jenkins pipeline authorship, Ansible playbook development and Terraform deployment are not established by these requests. The earlier personally developed Expedition CLI scripting and collaborative log-rate automation retain their own stronger authorship evidence.

Database/application integration includes SQL, PostgreSQL, Cassandra, Redis and Oracle-related requests; Power BI gateways/report refreshes; SAP cloud dependencies including BTP Event Mesh; Business Central; Salesforce; Keycloak; mobile backend/CRM/Istio gateway paths; SFTP report transfer; and SMTP connectors. The user corrected a Power BI/PostgreSQL request to port 5432 and explicitly recorded implementation on August 12, 2026. That supports a completed network-policy change, not a separately verified successful report refresh.

Scale is preserved at request level. Examples include twenty Cassandra nodes described as four per site across five sites, another fifteen-node/five-site request, nine monitored Azure Cassandra nodes in three groups, four Azure SCCM client servers, and two-data-center integration paths. These populations may overlap and must not be added into a total server estate. The twenty-node management request lists ports 22, 9042, 9160 and 7000; exact roles and restrictions belong to that request rather than a generic recommended database firewall policy.

The records show requirement correction as part of delivery. A Prisma Browser request supporting a Jira-to-AWS migration originally included a broad destination range and database/SSH ports. September clarification narrowed it to one host and RDP/3389. Another application request supplied inconsistent addresses for two URLs resolving to one host; the user checked DNS and confirmed that RDP already worked and only URL access was required. Those are concrete examples of reducing uncertainty and unnecessary requested access.


---

### AU09 Multi-cause AWS routing repair

The user assisted a colleague's application change and found a disabled BGP import filter on the AWS landing-zone firewall. An existing peer advertised broad internal scope, allowing unwanted routes from another domain into AWS. Re-enabling the intended import filter resolved that route-leak/path issue.

Residual traffic still exited one data-center domain and returned through another. The user adjusted AWS BGP import filtering and added selected core/Internet static routes to align paths. A stale VPN-firewall static then prevented the desired BGP tunnel route from being selected. After confirming it was no longer needed, the user removed it. The archive reports all routing issues resolved and a later successful application test.

This demonstrates successive fault isolation across route propagation, asymmetry and route preference, with validation beyond tunnel status. It does not establish ownership of the entire AWS account or an outage-duration metric.

### AU10 Other cloud routing and VPN work

The user configured/troubleshot Azure-to-data-center access, cloud-to-platform virtual services, GlobalProtect-to-AWS RDP and overseas Azure application paths. Changes involved core static routes, BGP/EIGRP redistribution, edge route injection and VPN policy in the actual traffic domain. Several routing/tunnel changes were resolved; others awaited DNS, application testing or endpoint remediation after reachability returned.

Access/dynamic-update problems blocked pushes to approximately a dozen cloud firewalls during another investigation. The record supports troubleshooting and access repair, not closure of every device. A later AWS source-NAT discussion asked why the translation existed and whether it remained necessary; no completed redesign follows.

### AU11 DNS security classification and certificate-dependent application access

A cloud application was reachable by address but failed name/certificate-dependent access. A DNS colleague verified Infoblox data and identified Palo Alto DNS categorization blocking the response. The user created a custom Anti-Spyware profile with a domain exemption, a security-profile group containing it, and applied it to relevant Prisma/Azure DNS rules.

Prisma DNS testing succeeded; Azure requester validation was pending. The profile work is personally attributable, while the colleague's DNS diagnosis remains credited to that role. Literal-address access did not resolve the certificate-name dependency.
