# What stays fixed when the edge changes

[Project overview and high-level diagram](README.md) · [Results from the original work](validation.md)

The training goal was to exchange two edge arrangements while keeping one application environment usable. Four cable roles mattered more than matching interface numbers: WAN, external integration, inside application and management. The FortiWiFi variant supplied DHCP. Its management path also required upstream permissions and local access to the firewall itself.

![What stays fixed when the edge changes — illustrative low-level view](detail.svg)

[Editable diagram](detail.dot) · [swap-contract.yaml](<swap-contract.yaml>)

## How to read the example

The [FortiOS DHCP excerpt](edge-dhcp.cli.txt) makes one part of the swap concrete. An endpoint on the integrated-wireless variant would receive an address in the example pool, the inside gateway, and a resolver. Check those three values on a fresh lease. A correct lease still does not establish that the application answers or that the management path works. The excerpt illustrates [vendor-documented DHCP syntax](https://docs.fortinet.com/document/fortigate/6.4.8/cli-reference/058620/config-system-dhcp-server); the addresses, interface and scope are fictional, and the historical software version is not asserted.

Match the four cable roles before changing the active edge. An integrated radio and an external AP can satisfy the same wireless role without using the same physical interface. The separately reported FortiAP installation is not assigned an unverified port.

## Diagnostic decisions

These are reconstructed review scenarios. The original reported outcomes are in [validation.md](validation.md).

| Symptom or observation | Check that distinguishes the causes | Decision |
| --- | --- | --- |
| Client gets wrong lease after swap | Check active DHCP owner, gateway and DNS on the test client. | Remove conflicting scope before blaming the application. |
| Application works but firewall management fails | Check the upstream management rule and local-in handling separately. | Forwarded traffic and traffic destined for the firewall are different paths. |
| After swapping back | Retest integration, application and management from their intended origins. | Historical three tests restored connectivity both ways; roughly five minutes included boot time. |

**Provenance:** This design view and companion example were created for the portfolio. The roles and decisions come from the project account; example values are synthetic and the sample was not deployed or replayed against the original environment.
