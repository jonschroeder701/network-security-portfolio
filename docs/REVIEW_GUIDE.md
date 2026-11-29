# Reading guide

[Portfolio](../README.md) · [All projects](../projects/README.md)

For a short review, read a project's **Problem**, **My contribution** and **Supported outcome**, then its architecture diagram. The runbook explains the engineering method; the evidence page and detailed notes support deeper discussion.

| Interest | Recommended sequence | What to look for |
|---|---|---|
| Hands-on Azure cloud networking | [Azure lab](../projects/01-AZURE_LAB/README.md) → [architecture](../projects/01-AZURE_LAB/DOCS/architecture.md) → [validation](../projects/01-AZURE_LAB/DOCS/validation.md) | Hub/spoke return paths, NSG precedence, Private Endpoint and managed identity; bounded module limits |
| Network security engineering | P14 → P02 → P05 → P37 | Scope, dependencies, App-ID, rule governance and evidence-aware validation |
| Data-center networking | P01 → P03 → P04 → P19 | Physical/logical coupling, HA, management dependencies and rollback gates |
| Application delivery | P22 → P07 → P35 → P12 | Listener/backend separation, WAF visibility, source identity and recovery |
| Routing and hybrid cloud | P13 → P34 → P33 → P26 | Redistribution, return-path analysis, requirement correction and migration risk |
| Architecture and platform integration | P16 → P20 → P21 → P30 | Segmentation, site variation, physical dependencies and explicit design limits |
| Automation and operational rigor | P14 → P28 → P32 → P40 | Authorship boundaries, ordered processing, missing data and reversibility |
| Technical enablement | P27 → P17 → P23 | Curriculum authorship, built labs and applied training |

The project index links every ID. The evidence ledger is supporting detail, not the recommended first reading surface. Open/design cases show judgment and engineering process; their status is prominent rather than hidden.

## Suggested case-study conversation

Explain the original problem and your responsibility. Walk through the diagram, identify the hardest dependency and describe the specific action you took. Show how you checked the result and what remained outside your evidence or ownership. Use exact counts only with their units and source meaning.

## Legacy and overlapping narratives

The [unified project index](../projects/README.md) includes eight additional narratives and two older summaries; see the [crosswalk](CONSOLIDATION_PLAN.md) before combining outcomes or equipment counts.

## Engineer-confirmed project distinctions

- [PA-3440 hardware refresh](../projects/03-firewall-hardware-refresh/README.md) and [separate PA-5400-family refresh](../projects/48-palo-alto-datacenter-refresh/README.md): both zero downtime.
- [Completed multi-phase VPN identity migration](../projects/15-vpn-identity-tenant-migration/README.md): historical rollback is not final status.
- [Agentic AP and BeOnPay](../projects/44-application-delivery/README.md): two distinct successful IGT application projects.
- [2,000-rule scripted subset](../projects/14-panorama-cleanup-scripting/README.md) within [10,000-rule cleanup program](../projects/47-firewall-policy-cleanup/README.md).
