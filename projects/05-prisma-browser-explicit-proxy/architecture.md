# P05 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
U["Off-network browser"] --> PAC["PAC and browser policy"]
PAC --> EP["Explicit Proxy"]
EP --> DNS["Internal DNS forwarding"]
EP --> SC["Service connection and routing"]
SC --> FW["Downstream security policy"]
FW --> APP["Internal application"]
ID["Identity groups"] -. "Entitlements" .-> PAC
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** The full Browser/Explicit Proxy stack was later confirmed completed. Specific DNS, decryption, Azure Portal, PAC and Apache authentication fixes were verified. Additional group normalization, infrastructure rules and temporary catchall removal remained follow-up work.

**Topology limits:** Need final post-hardening rule export/acceptance if documenting complete catchall removal. Browser behavior and application permissions remain distinct.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
