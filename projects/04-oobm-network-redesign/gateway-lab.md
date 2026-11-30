# Isolated gateway ownership and return-path exercise

[Design case](engineering-design.md) · [Editable diagram](gateway-lab.mmd) · [Synthetic IOS-style configuration](gateway-lab.cli.txt)

A new personal-account exercise using fictional lab values. It is not a FortiGate/Nexus production configuration or an executed migration. Use isolated simulation or hardware you control.

```mermaid
flowchart TD
J["Lab jump host"] --> R["Transit router"]
R --> A["Original gateway"]
R --> B["Replacement gateway"]
A --> LAN["Isolated management VLAN"]
B --> LAN
LAN --> E["Test endpoint"]
C["Independent console"] -. "Recovery access" .-> A
C --> B
```

| Role | Fictional lab address |
| --- | --- |
| Test endpoint | 10.62.40.20/24 |
| Shared gateway address, one owner at a time | 10.62.40.1/24 |
| Old routed link | 10.62.41.0/24 (transit router .1, old gateway .2) |
| New routed link | 10.62.42.0/24 (transit router .1, replacement .2) |

## Design rationale

Keep endpoint addressing stable and distinguish forwarding reachability to a transit interface from access to the endpoint subnet. Both gateways use separate routed transit links; never enable both instances of the management gateway. An independent console is mandatory.

## Staged example

The CLI excerpt creates a disabled SVI on the replacement and an active routed transit. It is not a full device configuration. Ensure VLAN and trunk connectivity, interface syntax, L3 capability and an isolated environment before using it. The upstream route to the management prefix must initially point to the old gateway, and the replacement must not own the gateway before the planned transfer.

| Gate | Expected observation |
| --- | --- |
| Stage | New transit reachable; replacement SVI remains down |
| Transfer | Original gateway disabled; upstream prefix redirected to replacement after ownership |
| Forward | New management connection from authorized lab source |
| Reverse | Endpoint returns via replacement; validate upstream route |
| Fail/rollback | Disable replacement, restore old gateway and old upstream route; repeat new-session test |

A management interruption may occur; do not infer zero downtime or a measured interval from this exercise. The fictional lab does not reproduce the production design or authorize deployment.
