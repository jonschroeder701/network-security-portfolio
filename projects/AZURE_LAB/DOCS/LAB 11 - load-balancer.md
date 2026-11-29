# Day 11 — Internal Load Balancer and health probes

## Temporary design

| Element | Configuration |
| --- | --- |
| Private frontend | `lb-internal` at `10.30.1.10` |
| Backend pool | `be-web` |
| Backends | `vm-data 10.30.1.4`, `vm-web2 10.30.1.5` |
| Probe | HTTP `hp-web`, port 8080, path `/` |
| Rule | TCP `Web8080`, port 8080 → 8080 |
| Server app | Python HTTP service returning VM hostname |

The temporary `vm-web2` required an additional public IP, NIC and OS disk; it was deployed only while needed and removed afterward.

## Tests

- Direct HTTP to `10.30.1.4:8080` returned `vm-data`.
- Direct HTTP to `10.30.1.5:8080` returned `vm-web2` after the service was started and a startup race resolved.
- A series of **30** new connections to the internal load balancer yielded **23** `vm-data` and **7** `vm-web2` responses in one observation window. This demonstrates both backends were used; it is not a statistically meaningful load-balancing guarantee.
- A backend application outage was simulated, with probe/convergence and new-connection behavior observed, then the service was restored.

## Cleanup

- Detached backend NIC configurations from the pool.
- Deleted `lb-internal`, `vm-web2`, `nic-web2`, `pip-web2`, and its managed OS disk.
- Subsequent inventory listed only three core VMs, their core disks, core NICs/public IPs and the storage endpoint.

## Key lesson

Azure Load Balancer is a transport-level balancing service. A healthy TCP listener, a valid HTTP probe, the application response, and the Azure backend health state answer related but different questions. Existing sessions and probe-based convergence should not be confused with zero downtime.
