# Separating storage, database and management traffic

**Technical review:** [Low-level design and diagnostic decisions](engineering-notes.md) · [Configuration or evidence example](switch-example.cli.txt) · [Historical validation](validation.md)

Switching and storage integration · five sites

I designed and deployed the network foundation for a storage and database rollout at five sites. The storage team specified the traffic roles. I determined where each role needed a switched path, a routed gateway, or a dedicated host-facing port.

## The engineering decision

Storage mirror and access traffic needed separate Layer 2 paths across the existing trunks. Database and management traffic each needed a Layer 3 gateway. Treating all four as routed networks would have misrepresented the requirement and complicated acceptance.

![The storage branch stays at Layer 2. Only the database and management branches have routed gateways in this design.](architecture.svg)

*The storage branch stays at Layer 2. Only the database and management branches have routed gateways in this design.* This diagram reconstructs the relationship using generic labels.

## What I did

**Define the two storage paths.** I separated mirror and access traffic into dedicated VLANs and extended them over the trunks required for the storage endpoints.

**Build routed access.** I created separate SVIs for database and management traffic and mapped the host data ports and out-of-band management ports to their corresponding roles.

**Reconcile the handoff.** Early snapshots showed some configured ports down because the hosts were not yet connected. The ports were later connected and accepted; I kept that distinction in the record.

[Validation notes and limits](validation.md) · [Editable diagram source](architecture.dot)
