# Site-edge go/no-go worksheet

A reconstructed review aid based on a two-site replacement. Use one copy per site: the old edges differed in their interfaces, DHCP, translation and VPN arrangements. The gates below illustrate how to stage the decision; they are not the original change ticket or a record of a rollback.

| Gate | Evidence to capture | Decision |
| --- | --- | --- |
| Before moving a client | Record gateway and DHCP ownership, resolver, expected source after NAT, selected hub path, management access and a known-good application request. Identify the old edge and how to regain local management. | Hold if the old service cannot be restored or if nobody can verify the remote side. |
| Client on the new edge | From a test client, obtain or renew a lease; inspect gateway and resolvers. Resolve the application name. | If these fail, check the local VLAN and DHCP ownership first. Avoid simultaneous DHCP servers for the same segment. |
| Beyond the hub | Compare the chosen remote route and hub path to the baseline. Test the application from the client; have the remote owner verify the expected return path if necessary. | A live tunnel or route adjacency alone is insufficient. Hold if the client cannot complete the request. |
| Resilience and handoff | Confirm approved HA behavior, management access and a repeat client transaction. Record time observed and who verified the application. | Accept only after the agreed checks pass. Record any unevaluated condition explicitly. |

**Rollback decision.** If a required service stays unavailable by the agreed decision point, stop moving clients. Restore the previous forwarding, gateway and DHCP ownership in the site-approved dependency order; avoid two devices claiming the gateway. Verify the original client lease, DNS, management, and a complete application transaction through the prior path. If the previous path also fails, preserve the observations and escalate rather than recording a successful rollback.

The project record reports both sites passed post-change testing and an observed interruption under one minute. That observation is not a rollback deadline or an SLA.

[Detailed design](engineering-notes.md) · [Historical validation](validation.md)
