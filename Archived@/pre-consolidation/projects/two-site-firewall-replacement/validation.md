# Replacing two site edges and preserving cloud reachability: validation notes

| What was checked | Result supported by the record | What the result establishes |
| --- | --- | --- |
| Site edge | DHCP, gateway, DNS and management checks passed. | An active firewall interface alone would not establish usable client service. |
| Forwarding | Application and hub-to-cloud tests passed. | Reachability does not establish cloud-side provisioning ownership. |
| Resiliency | HA was tested; reported cutover interruption was under a minute. | Final per-site HA modes and timings were not recorded. |

[Return to the case study](README.md)
