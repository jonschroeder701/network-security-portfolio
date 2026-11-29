# P42 — Qualification and rollout gates

Reconstructed planning workflow; no completed upgrades are implied.

```mermaid
flowchart TD
INV["Device and feature inventory"] --> QUAL["Exact platform and release qualification"]
QUAL --> PILOT["Qualified pilot pair"]
QUAL -. "Not qualified for ISSU" .-> EX["Separate exception plan"]
PILOT --> A["First peer and service checks"]
A --> B["Second peer and pair acceptance"]
B --> WAVE["Next qualified group"]
A -. "Failed acceptance" .-> REC["Maintain healthy path and recover"]
B -. "Failed acceptance" .-> REC
```

## Viewable diagram

![architecture diagram](architecture.svg)

[Editable Graphviz source](architecture.dot) · [Mermaid source](architecture.mmd)
