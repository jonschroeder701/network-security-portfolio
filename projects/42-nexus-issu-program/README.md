# P42 — Cisco Nexus NX-OS upgrade and ISSU qualification

**Project start:** October 20, 2026. **Status:** planning and qualification. **Ownership:** personally initiated and owned network upgrade work, as confirmed in the user's project statement.

[All projects](../README.md) · [Diagram](architecture.md) · [Runbook](runbook.md) · [Evidence](evidence.md) · [Technical notes](technical-notes.md)

## Problem and scope

Upgrade the Cisco Nexus routing/switching estate from NX-OS 10.3.6 to 10.5.6 using ISSU where qualified. Exact device count, model mix, role groups and completed wave dates have not been established. Existing OOBM access switches on NX-OS 10.3.6 are relevant context, not proof every Nexus device has that version.

## Personal contribution

Initiated the upgrade project, defined source/target releases and requested a detailed implementation plan. The supplied plan organizes discovery, hardware/feature qualification, redundant-path testing, a pilot, serialized pair upgrades, acceptance and recovery. The portfolio preserves this engineering planning as owned work without claiming the production upgrades have occurred.

## Engineering details

- Separate exact platform support, release-path eligibility and device-specific ISSU readiness.
- Group devices by hardware, role, feature set and boot mode rather than assuming one pilot qualifies the entire estate.
- Include vPC, port channels, routing adjacencies, single-attached endpoints, management recovery and firewall/F5 dependencies in baseline design.
- Validate persistent sessions and new application connections through the pair; management ping alone is insufficient for the planned acceptance scope.
- Treat firmware activation, intermediate releases and disruptive exceptions as separately recorded decisions.
- Preserve source images, configurations, console access and a device-specific recovery method.

## Outcome and limits

An implementation plan exists. No device-specific qualification, installed target version, measured interruption or completed production cutover is established. Release notation 10.3(6)M → 10.5(6)M appears in the supplied plan; confirm exact image/platform applicability before execution. This portfolio is not a current Cisco compatibility certification.

## Documentation and diagram package

[Source ownership](../../docs/OWNERSHIP.md) · [Project documentation map](documentation.md) · [Viewable architecture](architecture.svg) · [Editable Mermaid](architecture.mmd)

## Independent engineering exercise

[Independent maintenance qualification lab](qualification-lab.md) · [Read-only NX-OS checks](qualification-checks.cli.txt) — tested offline readiness and regression comparison.
