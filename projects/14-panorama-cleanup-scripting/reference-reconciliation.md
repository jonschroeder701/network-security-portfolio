# P14 — Reference Reconciliation

Reference relationships explain why object deletion and rule migration require ordered coverage. The supplied scripts preserve their historical modes and order; the diagram is a conceptual dependency view, not an assertion that one category order works for every configuration.

```mermaid
flowchart TD
OBJ["Address and service definitions"] --> GROUP["Groups and nested references"]
GROUP --> SEC["Security and NAT rules"]
GROUP --> OTHER["PBF and decryption references"]
PROFILE["Profiles and tags"] --> SEC
SEC --> CHECK["Shared and device-group coverage check"]
OTHER --> CHECK
CHECK --> LOAD["Ordered partial-load transcription"]
LOAD --> TEST["Commit, push and service validation"]
```

## Viewable diagram

![reference reconciliation diagram](reference-reconciliation.svg)

[Editable Graphviz source](reference-reconciliation.dot) · [Mermaid source](reference-reconciliation.mmd)
