# P41 — Ownership And Cutover

This follows the user-described manager migration sequence. Physical repatching and management ownership are separate tracks that converge at service acceptance; it is not an additional migration counted on top of the same cleanup work.

```mermaid
flowchart TD
OLD["Old manager effective configuration"] --> LOCAL["Retain configuration locally"]
LOCAL --> IMPORT["Import into new manager"]
IMPORT --> SPLIT["Separate local and template settings"]
SPLIT --> VALID["Resolve commit and push errors"]
VALID --> MERGE["Merge into existing groups and templates"]
MERGE --> DEDUP["Deduplicate and validate again"]
PORT["Physical cable and port migration"] --> ACCEPT["Policy, routing and service acceptance"]
DEDUP --> ACCEPT
```

## Viewable diagram

![ownership and cutover diagram](ownership-and-cutover.svg)

[Editable Graphviz source](ownership-and-cutover.dot) · [Mermaid source](ownership-and-cutover.mmd)
