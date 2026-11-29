# P17 — Lab Service Roles

Reconstructed from the supplied ASA and FortiGate lab diagrams. The arrangements are alternatives, not simultaneously active firewalls. The source shows application, DHCP and multicast roles; active DHCP ownership must be confirmed for the selected arrangement.

```mermaid
flowchart TD
SERVER["Application server: client services"] -->|"Application and multicast roles"| SW["Lab access switching"]
SW --> TERM["Training terminals"]
SW --> KIOSK["Test kiosk roles"]
SW --> FW["Selected firewall arrangement"]
FW --> EXT["External integration simulator"]
FW --> ADMIN["Approved administration"]
DHCP["DHCP source must be selected"] -. "Confirm active owner per arrangement" .-> SW
```

## Viewable diagram

![lab service roles diagram](lab-service-roles.svg)

[Editable Graphviz source](lab-service-roles.dot) · [Mermaid source](lab-service-roles.mmd)
