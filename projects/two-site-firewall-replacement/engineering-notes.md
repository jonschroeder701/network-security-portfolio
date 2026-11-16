# Preserving the client-to-cloud path

[Project overview and high-level diagram](README.md) · [Results from the original work](validation.md)

Each site had its own legacy interfaces, DHCP and translation rules. I preserved service intent while moving the on-premises edge and switching to Fortinet. ADVPN and OSPF provided the site-to-hub routing context; the AWS-side resources were outside my change. Testing a hub route and testing the application beyond it answered different questions.

![Preserving the client-to-cloud path — illustrative low-level view](detail.svg)

[Editable diagram](detail.dot) · [edge-migration.yaml](<edge-migration.yaml>)

## How to read the example

[Cutover and rollback decision worksheet](cutover-review.md)

Start at the lease, follow the selected route to the overlay hub, then account for the source address the cloud side will see. The test prefixes illustrate the reasoning, not the addressing or NAT behavior of either historical site.

## Diagnostic decisions

These are reconstructed review scenarios. The original reported outcomes are in [validation.md](validation.md).

| Symptom or observation | Check that distinguishes the causes | Decision |
| --- | --- | --- |
| Client has no usable lease | Read the address, mask, gateway and resolver after renewal. | Resolve DHCP/VLAN ownership before debugging the tunnel. |
| Tunnel up; application unreachable | Compare the selected remote prefix, permitted source and return-route expectation with the hub owner. | Tunnel establishment is a control-plane observation. |
| Service returns after convergence | Test from a client and verify management, HA and name resolution separately. | Historical interruption was reported under one minute; no synthetic timing is supplied. |

**Provenance:** This design view and companion example were created for the portfolio. The roles and decisions come from the project account; example values are synthetic and the sample was not deployed or replayed against the original environment.
