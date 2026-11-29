# P15 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status (engineer-confirmed November 2026):** The multi-phase GlobalProtect tenant migration was **completed** after the infrastructure team synchronized IGT Entra ID groups with Everi Active Directory. The earlier three-service rollback to the original tenant was a **temporary contingency**, not the final outcome. The four-VPN cutover report is another phase of the same effort; do not combine the counts.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P15 VPN authentication migration between Azure/Entra tenants

**Current evidence:** Read the October outcome table and appended detailed records before using this earlier source snapshot. Later confirmed results supersede earlier completion limits where explicitly stated.

**Personal work:** The user directly states that they encountered and fixed issues during migration of VPN authentication from one Azure tenant to another. This establishes hands-on troubleshooting and resolution. The supplied artifacts provide diagnostic detail, but do not yet identify every final setting changed, ownership of each platform, or the complete acceptance result. Preserve the resolution confirmation without inventing the exact fix.

**Problem and complexity:** VPN usability depended on several distinct layers: endpoint-to-portal HTTPS, server certificate checks, portal pre-login, SAML redirect to the intended identity tenant, signing trust and application return/ACS configuration, portal authentication, gateway authentication, tunnel establishment, and application access. The evidence includes on-premises GlobalProtect and Prisma Access application contexts, with observations on different December 2025 dates. These must not be presented as one synchronized attempt.

**Technologies and diagnostic material:** GlobalProtect client 6.2.7-1047, a PA-3250 visible in firewall logs, Prisma Access, Azure AD/Entra ID, SAML 2.0 metadata and AuthnRequests, XML/X.509, Windows WinHTTP, PanGPS/PanGPA/event logs, firewall authentication logs, Azure application registration redirect URIs, and a pcapng client capture. The support archive has 22 files spanning VPN, host, interface, route, process/service/driver and connection information; focused review does not imply the user manually ran every collection command.

**Recorded failures:** Eight client-log outcomes on December 11–12 show failed portal pre-login with WinHTTP 12030, reporting abnormal termination of the connection. The latest two failures follow a trusted-root server-certificate check and fail while receiving the pre-login HTTP response. They are not demonstrated SAML assertion rejections. Earlier untrusted-root warnings and other portal contexts remain separate observations. The UI screenshot describes a generic unreachable network/unresponsive portal.

**Identity evidence:** The metadata includes SAML SSO Redirect/POST bindings, Redirect logout, and one unique RSA-2048 signing certificate repeated four times in the XML. Its date-validity period covers the December observations; this does not prove correct firewall binding or full trust validation. Twenty offered claim identifiers describe schema, not actual issued assertions. Eleven decoded logged authentication-request occurrences reference the metadata's tenant context; repeated log occurrences are not eleven proven unique login attempts. The Azure application-registration Authentication page shows five return/ACS URI entries—one central and four regional—with no before-state identifying which changed.

**Success evidence and packet context:** Three overlapping December 15 firewall-log screenshots show one relevant successful pre-login row and two displayed successful SAML portal-auth rows. They do not establish three independent tests or final gateway/tunnel success. A separate December 17 capture has 92,373 packets over approximately 477 seconds; two portal-SNI TCP conversations show bidirectional TCP/TLS exchange, one ending with a captured-peer reset. Encrypted payloads were not decrypted, and the later trace does not establish the cause of earlier client failures.

**Outcome and metrics:** The user confirms fixing encountered migration issues. Exact cause/change relationships, number of users migrated, gateway/application acceptance, outage duration, and measured improvement remain open. Artifact counts measure evidence scope rather than business impact. Keep this case separate from the May 2026 GlobalProtect certificate-validation incident I01; the later diagnostic workaround is not this project's proven fix.

---

### AU14 VPN authentication migration and fallback

Three VPN authentication services were reverted to the original Azure tenant and confirmed working. Migration to the target tenant remained deferred for an Entra synchronization dependency owned by infrastructure/cloud teams. An affected VPN had pre-existing allowed-group and SAML certificate-validation issues; allowed groups were configured and the IdP certificate-validation setting was changed to restore access in that environment.

These are historical remediation actions, not a universal recommendation to disable certificate validation. At the original dated checkpoint, completed fixes and controlled rollback did **not yet** establish final target-tenant migration. Subsequent engineer confirmation establishes completion after identity-group synchronization; historic failure and fallback records remain valid. Configuration standardization remained planned at the recorded checkpoint.

## October 21 hardware, software and date additions

### VD021 — GlobalProtect host inspection dependency

**Recorded detail:** OPSWAT 4.3.4400.0

**Date/context:** 2025-12-11 15:45:33.127 client-log event; support bundle filename 2025-12-12

Client diagnostic component observation, separate from the GlobalProtect client build 6.2.7-1047 already recorded. Unrelated personal/desktop application versions in the support bundle are not promoted to professional experience.

**Sources:** D0250 in the [audit source register](../../docs/VERSION_DATE_REGISTER.md).

