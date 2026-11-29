# P05 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Core delivery completed; hardening follow-up. The full Browser/Explicit Proxy stack was later confirmed completed. Specific DNS, decryption, Azure Portal, PAC and Apache authentication fixes were verified. Additional group normalization, infrastructure rules and temporary catchall removal remained follow-up work.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### AU03 Prisma Browser implementation across policy layers

The user worked across four layers: infrastructure routing, Strata Cloud Manager browser/data controls, Explicit Proxy security policy and downstream firewall policy. They bulk-imported Mobile User policy as a starting point, then hardened, renamed and organized the Explicit Proxy rules. Existing source groups were expanded to include browser infrastructure where appropriate, and permitted management-host scope was updated.

The estate included Panorama, multiple FortiManager ADOMs and locally managed or unsynchronized devices. A central edit was not assumed to be a successful push everywhere. Specific checkpoints retained catch-all cleanup, object-group normalization and devices that were unreachable or unable to accept pushes. Later conversation confirms the full browser/Explicit Proxy stack, including traffic rules, Browser Customization, decryption and infrastructure routing, completed; remaining operational cleanup is separately tracked.


---

### AU06 Browser DNS, certificates, PAC and authentication

The user investigated off-network NXDOMAIN and proxy-certificate errors across local/browser resolution, cloud DNS forwarding, certificate profiles, decryption and PAC handling. Some DNS work was assisted by a colleague. Later direct confirmation identifies working internal DNS/decryption, Explicit Proxy certificate-profile/decryption exceptions, and verified PAC distribution. The intended PAC behavior used minimal DIRECT exceptions and sent corporate/internal/default traffic through the proxy for off-network access.

The archive reports an Azure Portal tunnel error resolved by removing the Azure domain/wildcard from Explicit Proxy internal-DNS scope; Mobile User scope had a separate reason to retain it. Later conversation also confirms PAC correction and an Azure decryption exemption. Keep these as stages/settings in the investigation instead of inventing one exclusive root cause.

Reverse-DNS forwarding toward internal resolvers restored a Kerberos-related application lookup/login for one environment while the other environment's DNS synchronization remained pending. A privileged-access application was restored through a scoped domain exception for Explicit Proxy category enforcement. Homepage/browser-timeout changes addressed repeated login prompts; remote-connection and IT browser-session timeouts were different settings.

The user resolved Apache authentication without a credential prompt by enabling HTTP authentication in SCM. A later selective media bypass was implemented using Browser Customization routing, PAC DIRECT exceptions and GlobalProtect split-tunnel exclusions, with successful verification. This is a scoped routing exception, not general bypass of security controls.

### AU07 Browser controls and endpoint/application boundaries

The user enabled ZIP/extension allowances for the network group and tested them. Screen sharing broke after Security changed SCM controls; a contractor-specific allowance was tested, and a later recurrence was resolved by restoring the prior working configuration with Security approval and user confirmation.

Remote audio was investigated with the vendor; an alternative access method and managed-laptop issuance were considered, but no browser audio feature repair is established. A reported disconnect interval did not recur. Missing SharePoint download controls were tested and attributed to account/application permissions rather than demonstrated network filtering. Some Jira/third-party allowlists and meeting-platform issues remained pending owner availability or testing.

## October 21 hardware, software and date additions

### VD028 — Prisma cloud service and active client setting

**Recorded detail:** Prisma Access 6.1.0; service PAN-OS 11.2.7; active GlobalProtect App 6.3.3-1121; Applications & Threat content 9157-10279

**Date/context:** 2026-10-13 screenshot filename

Visually verified service-configuration page. These cloud-side fields are separate from Panorama 11.2.12 and from the historical endpoint client 6.2.7-1047. An active app setting is not proof that every endpoint had installed that build.

**Sources:** D0070 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

