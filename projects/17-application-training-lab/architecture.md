# P17 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
A["ASA with external AP"] -. "Alternative arrangement" .-> SW["Application access switch"]
F["FortiWiFi with integrated wireless"] -. "Alternative arrangement" .-> SW
SW --> S["Application server"]
SW --> T["Two training terminals"]
EXT["External integration simulator"] --> A
EXT --> F
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** One built lab and a delivered class are confirmed. Integration-server and WAN checks were marked verified; a guide showed successful one-device installation/synchronization. Some Wi-Fi/licensing/comparison checks remained pending.

**Topology limits:** Need final DHCP ownership, remaining wireless checks and class attendance/assessment if those metrics are desired. Referenced unsupplied manuals were not read in this update.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
