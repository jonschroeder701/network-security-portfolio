# Reconstructing voice flows across three properties

**Technical review:** [Low-level design and diagnostic decisions](engineering-notes.md) · [Configuration or evidence example](flow-review.csv) · [Historical validation](validation.md)

Firewall policy · undocumented application paths

Three connected properties needed inter-property voice traffic permitted through their firewalls. I reconstructed the flows from firewall logs, drew the paths, and implemented the required rules. The diagram was an output of the investigation: there was no reliable starting map.

## The engineering decision

A flow seen between two locations is evidence for that observed relationship. It does not establish that every property talks directly to every other property. I used observed flows to drive the policy rather than assuming a full mesh.

![The three locations feed an evidence map. Arrows represent evidence feeding the design, not physical circuits or a confirmed mesh.](architecture.svg)

*The three locations feed an evidence map. Arrows represent evidence feeding the design, not physical circuits or a confirmed mesh.* This diagram reconstructs the relationship using generic labels.

## What I did

**Discover.** I examined firewall traffic records to identify inter-property conversations associated with voice services.

**Document.** I turned those observations into diagrams so the required flows and corresponding policy changes could be reviewed.

**Implement.** I created the inter-property rules. The available notes identify firewall work; they do not establish ownership of call control, voice VLANs or QoS.

[Validation notes and limits](validation.md) · [Editable diagram source](architecture.dot)
