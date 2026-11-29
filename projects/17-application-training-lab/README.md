# P17 — Application networking lab and field-service training

**Status as of October 18, 2026:** Lab built; training delivered.

[All projects](../README.md) · [Architecture](architecture.md) · [Implementation and validation](runbook.md) · [Evidence](evidence.md) · [Detailed notes](technical-notes.md)

## Problem

Provide a repeatable environment for technicians to learn application-network integration and alternate firewall arrangements.

## My contribution

Designed and built the lab, created role diagrams and a reversible firewall-swap guide, documented deployment/support processes and authored the supplied Fortinet provisioning guidance.

## Supported outcome

One built lab and a delivered class are confirmed. Integration-server and WAN checks were marked verified; a guide showed successful one-device installation/synchronization. Some Wi-Fi/licensing/comparison checks remained pending.

## Engineering details

- One application server, two mapped terminals and a Cisco 2960-CX access switch support two alternate firewall arrangements.
- The ASA variant uses an external AP; the FortiWiFi variant uses integrated wireless. These devices are alternatives, not an HA pair.
- Documented swap roles preserve WAN, external integration, application inside and management functions in both directions.
- The author-supplied guide covers serial access, central-manager onboarding, metafields, abstract-interface mapping, validation retry and synchronization.
- Mixed working notes disagree on active DHCP ownership; do not invent a final authoritative server.

## Remaining evidence

Need final DHCP ownership, remaining wireless checks and class attendance/assessment if those metrics are desired. Referenced unsupplied manuals were not read in this update.

## How to read this case

The narrative is based on the supplied reconciled inventory and change ledger. The diagram, runbook and any examples were reconstructed for this portfolio; they are not recovered production configurations or proof of a newly executed lab. Original logs, identities and proprietary network values are excluded. The 0 linked change records are evidence links, not a count of completed implementations.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)

[Additional engineering view](lab-service-roles.md)

## Additional swap-method validation (consolidated case study)

An accompanying project account records a roughly 90-minute virtual class for approximately 15 colleagues and **three reversible firewall-swap tests**. The observed interruption was reported at about five minutes including boot time; this is not a platform-availability SLA or a measured fleet-wide outcome. The two configurations were alternatives, **not an HA pair**. The FortiWiFi variant supplied DHCP, while the ASA variant used separate wireless; management, application, WAN, and external-integration roles had to be preserved at each switch.

The detailed cable-role reasoning, original-report validation notes, and an explicitly synthetic DHCP configuration excerpt are preserved in the [archived companion narrative](../../Archived@/pre-consolidation/projects/field-services-network-lab/README.md), [engineering notes](../../Archived@/pre-consolidation/projects/field-services-network-lab/engineering-notes.md), and [CLI demonstration](../../Archived@/pre-consolidation/projects/field-services-network-lab/edge-dhcp.cli.txt). The FortiAP installation remains separately attributed without inventing its wiring in this topology.
