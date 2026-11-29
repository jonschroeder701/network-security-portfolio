# Teaching technicians to swap network edges in one lab

**Technical review:** [Low-level design and diagnostic decisions](engineering-notes.md) · [Configuration or evidence example](swap-contract.yaml) · [Historical validation](validation.md)

Employer training environment · repeatable handoff

[Configuration example: DHCP on the integrated-wireless edge](edge-dhcp.cli.txt)

I built a training environment where field technicians could practice two edge arrangements against the same application and terminal network. I delivered a roughly 90-minute virtual class to about 15 colleagues. Three swap tests restored the required connectivity in both directions, with about five minutes of interruption including boot time.

## The engineering decision

The test was a physical equipment swap. Keeping the WAN, integration, application and management roles recognizable across both arrangements made the exercise repeatable. An HA failover design would test something different.

![Only one edge arrangement operates at a time. The separately confirmed AP installation is not placed in an unverified topology.](architecture.svg)

*Only one edge arrangement operates at a time. The separately confirmed AP installation is not placed in an unverified topology.* This diagram reconstructs the relationship using generic labels.

## What I did

**Build and stage.** I designed, cabled and configured the employer lab, staged the managed firewall workflow, and worked through interface mapping, installation and synchronization.

**Switch arrangements.** One documented arrangement used an ASA and separate wireless; the other used FortiWiFi with integrated wireless. Both served the same switched application and terminal segment.

**Teach recovery.** I checked integration and WAN connectivity, DHCP and the management path, then taught the workflow. I also installed and configured a FortiAP for this lab; its exact relation to the other wireless arrangements is not established.

[Validation notes and limits](validation.md) · [Editable diagram source](architecture.dot)
