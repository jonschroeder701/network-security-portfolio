# Offline logging pipeline measurement lab

[Case study](README.md) · [Editable diagram](measurement-lab.mmd) · [Synthetic counters](counter-fixture.json) · [Analyzer](analyze-counters.py)

**Independent portfolio exercise.** Fictional counters and simplified pipeline semantics, not historical production measurements. Run locally without credentials or devices.

```mermaid
flowchart TD
GEN["Synthetic event generator"] --> IN["Collector intake counter"]
IN --> Q["Bounded forwarding queue"]
Q --> OUT["Sender accepted-by-transport counter"]
Q --> DROP["Sender drop counter"]
OUT --> RX["Receiver application record counter"]
RX --> STORE["Indexed event IDs"]
IN -. "Aligned interval snapshots" .-> CHECK["Counter and time-window analysis"]
OUT --> CHECK
DROP --> CHECK
RX --> CHECK
STORE --> CHECK
```

## Measurement design

A green intake indicator does not establish external delivery. Observe one identified stream across sender, receiver and search/storage; record matching UTC boundaries and cumulative counters with explicit reset epochs. In an actual deployment, TCP acknowledgements establish transport progress, not durable application indexing. Compare application record IDs or sequence identifiers where available.

| Point | Measure | Limitation |
| --- | --- | --- |
| Intake | Delta of accepted input records | Does not establish forwarding |
| Queue | Start and end occupancy | A gauge, not a cumulative drop count |
| Sender | Sent and dropped deltas | Sent is defined by the specific platform |
| Receiver | Accepted application records | May lag sender due to buffering |
| Index | Unique searchable fixture IDs | Test duplicates and delayed indexing |

## Worked example

The supplied synthetic 20-second window uses 1,200 incoming records, 1,000 sent, 150 dropped and a queue increase of 50. Under the explicitly simplified lab model, these balance. Receiver count increases by 960, an apparent gap of 40 against the sender. That difference is a prompt to check delay, filtering and counting semantics, not proof that 40 records were lost. Wait through the known buffering interval and compare IDs before asserting loss.

## Run

```bash
python projects/24-panorama-logging-recovery/analyze-counters.py projects/24-panorama-logging-recovery/counter-fixture.json
python -m unittest discover -s tests -v
```

Expected fixture rates: intake 60/s, sent 50/s, drops 7.5/s and received 48/s. The analyzer rejects mismatched windows, reset epochs, declining cumulative counters and malformed values. It reports accounting residual and delivery gap without assigning a root cause.

## Acceptance and operational decisions

| Scenario | Expected analytical behavior |
| --- | --- |
| Same epoch, aligned timestamps | Report independent rates and queue change |
| Counter reset or rollover | Reject the interval; obtain fresh baseline |
| Receiver window differs | Reject comparison rather than subtract different windows |
| Receiver ahead or behind | Preserve signed gap; inspect buffering/filtering/semantics |
| Sustained sender drops | Escalate with queue trend, receiver evidence and approved investigation |
| Searchable records absent | Examine indexing and retention separately from intake |

Do not restart a collector, change log quotas, tune transport or infer guaranteed recovery from this offline exercise.
