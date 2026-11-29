# Container-platform network segmentation — implementation and validation

[Design](engineering-design.md) · [Project overview](README.md) · [CLI reference](operational-checks.cli.txt)

**Reconstructed runbook.** Use only for review or an authorized isolated lab. No actual production window, configuration or test log is reproduced. Every suggested check must be verified for the installed release and approved operating context. Expected results are not observed results.

| Gate | Expected test | Evidence boundary |
| --- | --- | --- |
| Segmentation | Six VLANs/SVIs present and intended routing | Three site snapshots showed six up/up |
| Relay | Confirm both configured relay targets for relevant node roles | Relay syntax does not prove DHCP server deployment |
| Ingress | Test each origin while retaining intended host/SNI | Four origin checks documented; not eight |
| Return path | Compare NAT source identity and reverse routes | Per-region final evidence not complete |
| Dependencies | Test approved registry, identity, DNS and logging paths | Test functional result, not merely firewall permit |
| Migration | Observe legacy/new steering and rollback origin availability | Later update reports five regional environments on new platform |
| Handoff | Validate application with owners | Network delivery is not cluster/software ownership |
