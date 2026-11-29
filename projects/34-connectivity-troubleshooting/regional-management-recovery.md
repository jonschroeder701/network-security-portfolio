# P34 — Regional Management Recovery

Reconstructed diagnostic relationships from the October 19 recovery. This is not a packet-accurate topology or a statement that every leg was direct. The user confirmed corrections to tunnel exclusion, multiple routes, logging, private-tunnel administration and FortiManager connectivity.

```mermaid
flowchart TD
USER["Prisma remote user"] --> VPN["Included tunnel destination"]
VPN --> DC["Data-center core and security routing"]
DC --> SITE["Regional core routing"]
SITE --> PRM["Regional perimeter firewall"]
PRM --> TARGET["Target firewall private tunnel"]
TARGET --> GUI["HTTPS administration on TCP 8443"]
TARGET -->|"Correct internal source and TCP 541"| FMG["FortiManager"]
RETURN["Reply-route and session-log checks"] -. "Verify each reverse hop" .-> DC
RETURN -. "Verify local-in and next hop" .-> PRM
```

## Viewable diagram

![regional management recovery diagram](regional-management-recovery.svg)

[Editable Graphviz source](regional-management-recovery.dot) · [Mermaid source](regional-management-recovery.mmd)
