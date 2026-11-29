# Ingress and dependency paths at one site

[Project overview and high-level diagram](README.md) · [Results from the original work](validation.md)

The six role networks were load-balancer management, management nodes, management services, cluster VIPs, workload nodes and workload services. I implemented VLANs, SVIs and node DHCP relay. The inbound path also had to work for existing services, so a successful request to the weighted name was weaker evidence than testing each translated origin.

![Ingress and dependency paths at one site — illustrative low-level view](detail.svg)

[Editable diagram](detail.dot) · [site-roles.yaml](<site-roles.yaml>)

## How to read the example

[Origin coverage worksheet (CSV)](origin-coverage.csv) — eight unexecuted test slots for four origins before and after a planned HA transition. The record confirms testing of the four origins; it does not establish eight successful runs.

The YAML assigns six synthetic VLAN numbers to the six roles. Only the two node roles are marked for relay. The four test aliases describe four independent ingress checks; they are not four extra sites.

## Diagnostic decisions

These are reconstructed review scenarios. The original reported outcomes are in [validation.md](validation.md).

| Symptom or observation | Check that distinguishes the causes | Decision |
| --- | --- | --- |
| One weighted-name request succeeds | Test each of the four origin paths and verify the expected application response. | Historical record covers all four origins; complete origin-by-HA coverage remains unknown. |
| Node has no lease | Verify correct role VLAN, gateway SVI and relay destination against the network plan. | Rule out a missing helper before assigning a cluster fault. |
| Node addressed but image dependency inaccessible | Compare DNS result, FQDN policy and firewall disposition for a new session. | Network integration is demonstrated; cluster installation is not attributed to me. |

**Provenance:** This design view and companion example were created for the portfolio. The roles and decisions come from the project account; example values are synthetic and the sample was not deployed or replayed against the original environment.
