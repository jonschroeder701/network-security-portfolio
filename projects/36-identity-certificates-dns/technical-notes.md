# P36 — Detailed evidence notes

[Project overview](README.md) · [Evidence](evidence.md)

**Current status:** Recurring workstream; scoped outcomes. 34 tagged records preserve specific work. An August 3, 2026 personal note confirms deletion of two unused authentication profiles, an IdP profile and metadata certificate after reference checks; deferred tenant migration remains separate.

These selected passages retain technical detail and historical checkpoints from the supplied summaries. “The user” means the portfolio author. References to recordings/configuration exports describe the inventory’s earlier review; those underlying artifacts were not newly supplied or re-inspected for this build. Earlier checkpoints do not override the current conclusion above. New examples mentioned in source material are not historical implementation evidence.

### P36 — Identity, certificates, administrative access and DNS dependencies

The records add a dated operational trail for SAML URL troubleshooting, VPN certificate maintenance, User-ID group/domain-controller access, FortiAuthenticator reachability and Keycloak external dependencies. One early Prisma issue was intermittent SAML failure when switching gateways; vendor-assisted diagnosis pointed to Azure application URL configuration. Preserve it separately from the later Azure/Entra tenant migration.

Administrative-access design included using Delinea-controlled privileged access to inspect export permissions and incrementally test role settings, then remove unsuccessful additions. Another plan proposed a limited local role for configuration export and administrator/role management, template-based distribution, separate Delinea records and weekly Ansible password rotation. This establishes a least-privilege design and intended automation, not completed script authorship or deployment.

DNS and directory work includes staged Infoblox-to-regional-DNS policies in two FortiManager packages, reverse lookup forwarding using `in-addr.arpa` and a Prisma service connection, domain-controller group maintenance for User-ID, directory-group access for identity-aware policies and Axonius LDAP/LDAPS requirements on 389/636. The user noted existing groups already covered several destinations and proposed adding only three missing servers in one estate. This supports dependency analysis and restrained policy changes without claiming ownership of the whole identity platform.

Certificate requests include renewal before November 8, 2025, a site VPN certificate, BYOD VPN and a later two-site gateway update. One request outlined CSR, CA signing, chain import, service-profile replacement, commit and client trust checks; a related request was canceled. Generic example CA/key choices and private key material are not treated as deployed facts.

The staged legacy SAML cleanup has a later explicit action: an August 3, 2026 personal note records deletion of two unused authentication profiles, an IdP profile and a metadata certificate after confirming no remaining references. This supplements the initial plan to wait one week after removing the legacy client-authentication entry. It does not establish that the separately deferred target-tenant migration completed.
