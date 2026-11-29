# Moving remote-access VPNs between identity tenants: validation notes

| What was checked | Result supported by the record | What the result establishes |
| --- | --- | --- |
| Identity handoff | Login succeeded with the new firewall-side configuration. | Identity team owned the tenant configuration. |
| Remote access | Gateway and tunnel established. | Portal success alone would miss a gateway failure. |
| Service | A protected resource was reachable after connection. | No claim that every user or application was tested. |

[Return to the case study](README.md)
