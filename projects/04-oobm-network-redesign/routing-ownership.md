# P04 — Routing Ownership

The supplied OOBM design places the OSPF endpoints on the FortiGate cluster and DCI SVIs; the new OOBM core pair carries that transit at Layer 2. Exact routing parameters and deployment remain subject to final LLD validation. This clarifies a relationship that a simple device-level HLD can obscure.

```mermaid
flowchart TD
GW["Existing management gateways"] --> FG["FortiGate HA: new gateway owner"]
FG -->|"Dedicated transit VLAN"| L2["Nexus OOBM vPC pair: Layer 2 transit"]
L2 --> D1["DCI peer A: transit SVI"]
L2 --> D2["DCI peer B: transit SVI"]
D1 --> NET["Corporate routing domain"]
D2 --> NET
FILTER["Reviewed prefix export and active routes"] -. "Controls advertisement" .-> FG
```

## Viewable diagram

![routing ownership diagram](routing-ownership.svg)

[Editable Graphviz source](routing-ownership.dot) · [Mermaid source](routing-ownership.mmd)
