# P36 — Architecture and engineering relationships

[Project overview](README.md) · [Diagram source](architecture.mmd) · [Addressing convention](../../docs/ADDRESSING.md)

```mermaid
flowchart TD
ACCESS["Administrative or VPN access"] --> TRUST["Certificate / SAML trust"]
ACCESS --> AAA["AAA and permitted role"]
TRUST --> DNS["DNS / directory dependencies"]
AAA --> DNS
DNS --> TEST["Path and privilege acceptance"]
REF["Object reference review"] --> TRUST
```

This is a reconstructed logical relationship diagram. Solid arrows describe the relationship in the case; dashed arrows mark a dependency, alternative, fallback or separate workstream as labeled. Arrows do not establish all physical hops, an exhaustive security boundary, encrypted transport, deployment completion or tested redundancy.

**Current evidence:** 34 tagged records preserve specific work. An August 3, 2026 personal note confirms deletion of two unused authentication profiles, an IdP profile and metadata certificate after reference checks; deferred tenant migration remains separate.

**Topology limits:** Need final role matrices, certificate trust checks and ownership-confirmed renewal/rotation evidence for specific requests.

Functional labels replace private device/site identities. Concrete examples use the shared synthetic address register; no original-to-replacement map is published.

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
