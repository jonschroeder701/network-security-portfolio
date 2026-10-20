# Palo Alto Data-Center Firewall Refresh

## Scope

In September 2026, I completed an engineering-led refresh of four Palo Alto HA pairs—eight appliances total—across two data centers, moving from the PA-3200 to the PA-5400 family.

## My contribution

- Owned the end-to-end engineering work for the refresh.
- Prepared and configured replacement firewalls, accounting for local configuration dependencies not covered by Panorama templates.
- Confirmed Panorama synchronization and HA health, and prepared management, HA, and console connectivity.
- Coordinated the physical cable moves with remote-hands staff.

## Outcome

The refresh completed with zero downtime and no reported issues.

## Scope and diagram boundary

This summary shows the overall project scope only. It does not show production topology, site identifiers, or how the four HA pairs were distributed between the two data centers.

```mermaid
flowchart TB
  SCOPE["Two-data-center scope"] --> PAIRS["4 HA pairs / 8 appliances total"]
  PAIRS --> FAM["PA-3200 to PA-5400 families"]
  FAM --> READY["Configured and synchronized with Panorama; HA readiness confirmed"]
  READY --> DONE["Completed September 2026"]
  DONE --> RESULT["Zero downtime and no issues reported"]
```

Editable Mermaid source: [datacenter-refresh-scope.mmd](../../diagrams/datacenter-refresh-scope.mmd)
