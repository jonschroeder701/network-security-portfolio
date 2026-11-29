# P16 — Migration Dependencies

This view combines the supplied regional migration design and requirements corrections. Counts of underlays/overlays describe the reviewed design. Actual acceptance is retained at the site/change level.

```mermaid
flowchart TD
RULE["Legacy policy and actual use"] --> FMG["Hardened package and site variables"]
NAT["Public and private NAT mappings"] --> FMG
ROUTE["Core routes and retained integration"] --> CUT["Controlled site cutover"]
FMG --> CUT
UNDER["Two underlays and four overlays"] --> CUT
CUT --> NET["Routing and HA checks"]
CUT --> APP["Application and origin checks"]
NET --> ACCEPT["Per-site acceptance"]
APP --> ACCEPT
```

## Viewable diagram

![migration dependencies diagram](migration-dependencies.svg)

[Editable Graphviz source](migration-dependencies.dot) · [Mermaid source](migration-dependencies.mmd)
