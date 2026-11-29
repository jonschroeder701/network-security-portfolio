# P28 — Measurement Quality

This is the reconstructed measurement-quality model for the supplied automation work. Source verification and actual completeness remain separate from ownership; a missing sample is not a zero-rate observation.

```mermaid
flowchart TD
SOURCE["Verified incoming-log metric"] --> SAMPLE["Timestamped five-minute sample"]
SAMPLE --> UNITS["Gauge or counter and units"]
UNITS --> RESET["Gap, duplicate and reset handling"]
RESET --> SERIES["Qualified observation window"]
SERIES --> DASH["Grafana time series"]
SERIES --> SIZE["Retention and capacity assessment"]
ERROR["Collector failure record"] -. "Do not substitute zero traffic" .-> RESET
```

## Viewable diagram

![measurement quality diagram](measurement-quality.svg)

[Editable Graphviz source](measurement-quality.dot) · [Mermaid source](measurement-quality.mmd)
