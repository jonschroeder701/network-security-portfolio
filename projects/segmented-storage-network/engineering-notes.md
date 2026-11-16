# Where each traffic class terminates

[Project overview and high-level diagram](README.md) · [Results from the original work](validation.md)

The difficult part was deciding which networks needed a gateway at all. Mirror and storage access had distinct Layer 2 requirements; database and management traffic needed routed interfaces. Five sites received the design. One recorded site had four database hosts, eight data ports, four management ports and two existing trunks. Those are site-specific observations, not fleet totals.

![Where each traffic class terminates — illustrative low-level view](detail.svg)

[Editable diagram](detail.dot) · [switch-example.cli.txt](<switch-example.cli.txt>)

## How to read the example

Compare the access port VLAN with its role, then follow that VLAN across the trunk. The two example /26 subnets terminate on separate SVIs. The storage VLANs have no SVI in the excerpt. Interface names, VLAN IDs and addresses are fictional; the excerpt omits platform prerequisites and existing configuration.

## Diagnostic decisions

These are reconstructed review scenarios. The original reported outcomes are in [validation.md](validation.md).

| Symptom or observation | Check that distinguishes the causes | Decision |
| --- | --- | --- |
| Mirror/access VLAN exists but traffic fails across switches | Compare VLAN membership and allowed VLANs at both ends of each existing trunk. | Repair the missing role on the affected trunk; VLAN existence alone proves little. |
| Database SVI is up but a server port is down | Compare the port assignment against host cabling and link state. | Record provisioned separately from attached. Later handoff confirmed attachment. |
| Management responds but replication health is unknown | Verify the management gateway separately; ask storage owners for a storage test. | Do not infer replication, latency or failover from a ping. |

**Provenance:** This design view and companion example were created for the portfolio. The roles and decisions come from the project account; example values are synthetic and the sample was not deployed or replayed against the original environment.
