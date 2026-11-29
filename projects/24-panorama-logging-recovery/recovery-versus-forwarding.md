# P24 — Recovery Versus Forwarding

The storage recovery, plugin trial, endpoint correction and later forwarding loss are related but distinct events. The last node remains an investigation; no invented final root cause or remedy is shown.

```mermaid
flowchart TD
RESIZE["Failed system-disk resize"] --> RESTORE["Restore prior VMDK and synchronize"]
RESTORE --> DISKS["224 GB system plus eight 2 TB log disks"]
DISKS --> HEALTH["Collector connection and health restored"]
PLUGIN["Plugin downgrade: commit failure"] --> REVERT["Restore plugin version"]
REVERT --> ENDPOINT["Correct commercial cloud endpoint"]
ENDPOINT --> CLOUD["Cloud log visibility restored"]
HEALTH --> LOSS["Separate TCP forwarding-loss investigation"]
CLOUD --> LOSS
```

## Viewable diagram

![recovery versus forwarding diagram](recovery-versus-forwarding.svg)

[Editable Graphviz source](recovery-versus-forwarding.dot) · [Mermaid source](recovery-versus-forwarding.mmd)
