# P12 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
A["HA host serving traffic"] -. "Preserve service" .-> APP["Applications"]
B["Maintenance host"] --> U["Host upgrade"]
U --> FAIL["Access / tenant / link faults"]
FAIL --> REC["Vendor rollback and role correction"]
REC --> RETRY["Successful retry and optics replacement"]
RETRY --> TEST["Tenant / link / HA checks"]
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** Later evidence confirms vendor-assisted recovery/rollback, successful retry and F5 optic replacement restoring links and tenants. This supersedes the earlier unresolved-upgrade snapshot.

**Topology limits:** Need final per-host software/tenant/HA outputs and exact acceptance scope. No definitive universal platform-service root cause is supplied.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
