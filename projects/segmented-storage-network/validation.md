# Separating storage, database and management traffic: validation notes

| What was checked | Result supported by the record | What the result establishes |
| --- | --- | --- |
| Switching | Two storage VLAN roles were carried without a claimed routed gateway. | Trunk configuration alone is not a replication test. |
| Host attachment | One example had four hosts, eight data ports and four management ports. | This is one site's example, not a five-site device total. |
| Acceptance | The later handoff confirmed connected and accepted ports. | No throughput, MPIO, storage failover or RPO claim is made. |

[Return to the case study](README.md)
