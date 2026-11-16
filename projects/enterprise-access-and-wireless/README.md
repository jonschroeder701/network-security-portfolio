# Network access across 30 properties, wireless support across six

**Technical review:** [Low-level design and diagnostic decisions](engineering-notes.md) · [Configuration or evidence example](endpoint-review.yaml) · [Historical validation](validation.md)

Aruba ClearPass and wireless operations

I frequently used Aruba ClearPass to authorize device MAC addresses and profile endpoints across 30 properties. Separately, I supported Aruba wireless at six properties, troubleshooting and resolving service issues. These are two different operational responsibilities and two different counts.

## The engineering decision

An endpoint can be in range of a working AP and still lack network access. Equally, a valid device record tells me little about interference or a down AP. In a support case those are different evidence paths: device identity and authorization on one side, radio and coverage conditions on the other.

![Two diagnostic workstreams; property counts refer to operational scope. No shared physical topology or controller architecture is inferred.](architecture.svg)

*Two diagnostic workstreams; property counts refer to operational scope. No shared physical topology or controller architecture is inferred.* This diagram reconstructs the relationship using generic labels.

## What I did

**Endpoint access.** I worked with MAC authorization and device profiles in ClearPass. Historical notes also describe switch-port settings for incompatible endpoints.

**Wireless service.** My troubleshooting included down APs, channel/interference checks and coverage heat maps; AirWave was among the tools in the operating environment.

**Scope the result.** The records establish recurring access operations and wireless issue resolution. They do not establish how many devices were profiled or an estate-wide RF redesign.

[Validation notes and limits](validation.md) · [Editable diagram source](architecture.dot)
