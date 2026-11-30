# Palo Alto Data-Center Firewall Refresh — Separate PA-3200/PA-5400 Project

## Scope

In September 2026, I completed an engineering-led refresh of four Palo Alto HA pairs—eight appliances total—across two data centers, moving from the PA-3200 to the PA-5400 family. **This was a separate refresh** from the [PA-3440 replacement program (P01)](../03-firewall-hardware-refresh/README.md), which replaced PA-5220 and PA-3250 devices. The two hardware descriptions must not be treated as contradictory versions of a single project.

## My contribution

- Owned the end-to-end engineering work for the refresh.
- Prepared and configured replacement firewalls, accounting for local configuration dependencies not covered by Panorama templates.
- Confirmed Panorama synchronization and HA health, and prepared management, HA, and console connectivity.
- Coordinated the physical cable moves with remote-hands staff.

## Outcome

This project completed with zero downtime, as confirmed by the engineer. The separate P01 refresh also completed with zero downtime; the figures and appliance generations from the two projects are not combined.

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

Editable Mermaid source: [datacenter-refresh-scope.mmd](../../resources/diagrams/datacenter-refresh-scope.mmd)

## Engineering deep dive

[Detailed architecture and LLD decisions](engineering-design.md) · [Implementation and acceptance runbook](engineering-runbook.md) · [Read-only CLI reference](operational-checks.cli.txt)
