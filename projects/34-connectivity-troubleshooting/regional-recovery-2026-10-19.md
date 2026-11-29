# Regional management and routing recovery — October 19, 2026

#### regional office multi-firewall routing and FortiGate management recovery — 19 October 2026

The user diagnosed and corrected a multi-hop network-access problem affecting an regional office, traversing Prisma tunnels, regional FortiGate firewalls, core routers and data-center routing. The investigation combined packet captures at successive firewalls, FortiGate debug-flow/local-in analysis, interface and administrator-trust configuration review, traffic logs, route lookups and traceroute. Internal addresses, interface names and site identifiers are intentionally generalized.

**Changes and fixes recorded by the user:**

- Removed the office subnet from Prisma tunnel exclusions so the intended traffic could use the required tunnel path.
- Added missing routes on the regional PRM firewall and at the site-core and data-center-core routing layers. The site core lacked routes for two corporate/Prisma /16 networks; the user suspected earlier changes had not been saved before a power event.
- Corrected logging visibility: affected security policies had been configured to log security events only, so traffic/session events needed for path diagnosis were absent. The user enabled the necessary logging and then observed reply traffic reaching the regional PRM firewall.
- Restored administrative HTTPS reachability on the logical VPN tunnel interface of the UPS firewall. HTTPS administration remained disabled on public-facing interfaces, consistent with the stated security constraint. The management service used TCP 8443.
- Corrected FortiManager connectivity: TCP 541 had been denied on the PRM firewall, and the UPS firewall had an incorrect FortiManager source address. The source was changed from the public-side address to the firewall's internal management-interface address.
- Corrected return routing on the data-center security layer and removed/repaired an unexpected static route that was sending the office's the affected private management subnet subnet toward an unrelated NVR gateway.

**Diagnostic findings and outcome limits:** Initial captures showed the TCP/8443 request traversing the upstream firewall and arriving at the target firewall; local-in handling was a key checkpoint. The user later reported reply traffic at the PRM firewall but not at the VPN firewall, prompting return-path investigation. A traceroute from the PRM firewall to a client address returned !H from an intermediate router; the PRM routing table showed the destination /16 as directly connected through a core VLAN, so the traceroute response alone did not identify the selected next hop. The user's final summary lists the route, logging, administrative-access, FortiManager and unexpected-static-route issues as encountered and fixed. A separate explicit final browser validation of the GUI is not present in the retained discussion.

**Experience represented:** multi-vendor and multi-layer route tracing; packet-capture correlation across firewalls; FortiGate local-in and management-plane troubleshooting; safe administrative access over a private tunnel; FortiManager reachability; logging remediation; and correction of forward and return paths across regional and data-center core routing.


[Diagnostic relationship diagram](regional-management-recovery.md)
