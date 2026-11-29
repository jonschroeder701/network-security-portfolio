# P28 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Author-confirmed measurement work; final collector artifact missing. Weekly notes describe collection setup and a two-week observation plan. The final production playbook, approved OID/API mechanism, scheduler and exported time series are not recovered in this package; ownership of the supplied work is confirmed by the author; complete collection coverage is not established.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P28 — Collaborative five-minute Panorama log-rate collection

### Need, scope and personal role

The user worked with a colleague to collect incoming log-rate measurements from two Panorama environments at five-minute intervals and use Grafana to observe approximately two weeks of data. The aim was to replace isolated capacity observations with a time series that could inform logging decisions. The archive describes collaboration and setup; the working-session video shows a colleague primarily sharing and editing automation. It is not evidence that the user independently authored the full Ansible implementation.

The 25 September 2026 session shows Ansible/YAML adaptation from a pre-existing VPN-user collection playbook, exploration of the Palo Alto operational XML API, authentication/module issues, and consideration of SNMP and SNMPv3/MIB discovery. A visible Ansible attempt failed because a referenced `panos_api_key` module/collection was unavailable. Inventory warnings also appeared. One operational request returned error 17 with `debug not available to xmlapi clients`. This is a concrete limitation encountered in the attempted collection path, not proof that all operational data is unavailable through APIs.

### What the evidence does and does not show

- The user collaborated on monitoring automation and helped pursue the five-minute log-rate requirement for two managers.
- The working session evaluated an API path and an SNMP alternative and exposed module/API-access constraints.
- A visible end-of-session Grafana panel showed GlobalProtect current users at 1,864. That is a VPN-user metric, not 1,864 logs per second and not a successful demonstration of the desired log-rate metric.
- Later weekly notes describe the log-rate collection setup and two-week measurement plan. A complete final playbook, final OID/API command, scheduler configuration and final time-series export are not supplied.
- Five-minute polling implies a target of 288 samples per day per manager, or 4,032 over 14 days if uninterrupted. These are mathematical schedule expectations, not measured historical collection totals.
- Two observed CLI snapshots, approximately 4,638 and 1,472 incoming logs per second, are samples from the logging investigation. They are not certified platform capacity limits or benchmark results.

### Outcome and portfolio treatment

This supports collaborative automation requirements, Ansible troubleshooting, API/SNMP investigation, Grafana familiarity and capacity-measurement planning. The new repository includes an explicitly synthetic, offline metric-analysis example with data validation and gap detection. It does not claim to reproduce the original operational collector or to have successfully queried a production device. A future publishable collector would need the actual approved source mechanism, credential handling, timestamp semantics, units and error behavior verified in a lab.
