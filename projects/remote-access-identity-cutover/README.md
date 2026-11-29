# Moving remote-access VPNs between identity tenants

**Technical review:** [Low-level design and diagnostic decisions](engineering-notes.md) · [Configuration or evidence example](profile-bindings.yaml) · [Historical validation](validation.md)

Authentication migration · four VPNs · final cutover phase of the same multi-phase program recorded in [P15](../15-vpn-identity-tenant-migration/README.md)

I moved the firewall-side authentication configuration for four GlobalProtect VPNs to a new Entra tenant. The services supported a population of about 10,000; they were backup or limited-use paths, so that figure describes the covered population, not concurrent sessions. I received no reports of lost user access during the migration.

## The engineering decision

A successful sign-in proves that an identity provider issued a response. It does not prove that the gateway accepted it, that a tunnel came up, or that a protected application is reachable. I kept the old profile available while testing the replacement so I could reverse the firewall-side selection without rebuilding trust under pressure.

![The dotted branch is the retained profile selection. It is a rollback option, not a second authentication hop.](architecture.svg)

*The dotted branch is the retained profile selection. It is a rollback option, not a second authentication hop.* This diagram reconstructs the relationship using generic labels.

## What I did

**Trust handoff.** Infrastructure supplied the tenant metadata and certificates. I imported the material and updated the firewall references for sign-in, signing trust and certificate profiles.

**Coexistence.** I used old and new authentication and TLS profile selections during the transition. The old profile gave me a known path back if a new trust reference failed.

**Acceptance.** I tested a user login, gateway/tunnel establishment and access to a protected resource. The work covered all four VPN services; no per-user test count is available.

[Validation notes and limits](validation.md) · [Editable diagram source](architecture.dot)

## Relationship to the interim rollback
Earlier in the same migration, three VPN services were temporarily returned to the original tenant while group synchronization was incomplete. The migration was subsequently completed after IGT Entra ID synchronized required groups with Everi Active Directory, as confirmed by the engineer in November 2026. The three-service rollback is **not** a second independent project or additional VPN count. The historical four-VPN acceptance narrative is retained as evidence for the cutover phase; it is not proof of testing every user.
