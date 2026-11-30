# Panorama policy and template reconciliation — engineering design

[Project overview](README.md) · [Implementation and acceptance](engineering-runbook.md) · [CLI reference](operational-checks.cli.txt) · [Editable diagram](engineering-design.mmd)

**Artifact classification:** Reconstructed from the existing public project account. Diagram relationships and lab examples are not production exports, approved as-built drawings, or proof of execution. Where the source does not establish exact topology, values or results, the example is explicitly illustrative.

## Logical architecture

```mermaid
flowchart TD
LOCAL["Firewall local rules and objects"] --> INV["Effective configuration inventory"]
DG["Existing device-group hierarchy"] --> INV
TPL["Existing template stack"] --> INV
INV --> CLASS["Classify local, Shared, device-group and template ownership"]
CLASS --> OBJ["Rename collisions and reconcile object definitions"]
OBJ --> REF["Resolve references and relocate rules"]
REF --> MERGE["Merge template settings and Expedition deduplication"]
MERGE --> COMMIT["Candidate validation and Panorama commit"]
COMMIT --> PUSH["Scoped device-group and template push"]
PUSH --> HA["Managed firewall HA pair"]
HA --> CHECK["Traffic, VPN and synchronization acceptance"]
CHECK -. "Unexpected delta: stop and restore approved baseline" .-> INV
```

## Design problem and ownership

I migrated locally managed VPN configuration into the existing Panorama device-group and template structure. The source record confirms successful synchronization and zero downtime; it does not establish that every firewall in the enterprise was migrated.

| Configuration domain | Target ownership | Reconciliation question |
| --- | --- | --- |
| Address, service and application objects | Shared or device group, according to consumers | Same name and different meaning? Same meaning under different names? |
| Security/NAT policy | Correct device group and pre/post rule placement | Does effective order or scope change? |
| Network, interface and VPN settings | Existing template stack where intended | Which local settings, variables and overrides must remain? |
| GlobalProtect configuration | Relevant portal/gateway and template scope | Are split-tunnel exclusions and certificate references valid? |

## Design decisions

- Map effective policy before moving an object: a Shared conversion can widen visibility, and inherited rule order can change policy behavior.
- Resolve definitions and references before commit/push. Treat candidate validation, Panorama commit and device push as different gates.
- Preserve local/central ownership boundaries; never assume a template push can safely overwrite all local configuration.
- Compare both HA members and service paths after deployment; a green Panorama job is not sufficient acceptance.

## Failure modes documented in the project

Missing split-tunnel exclusion reference; disabled template pushes; undefined template variables; plugin validation failure; and a device-group/template reassignment issue. These were distinct incidents, not one universal commit error. See [technical evidence](technical-notes.md) for the source boundaries.

## Synthetic ownership example

| Object / setting | Before | Intended after |
| --- | --- | --- |
| APP-SERVER | Local address object | Device-group object, or Shared only if multiple consumers need it |
| APP-HTTPS | Local service | Reconciled object at appropriate scope |
| VPN-APP rule | Local policy | Explicitly positioned centrally managed rule |
| Gateway variable | Undefined on candidate | Device-specific assignment, then validate |

No actual production names, exports, or XML are included.
