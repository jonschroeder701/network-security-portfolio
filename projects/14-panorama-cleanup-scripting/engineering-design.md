# Dependency-aware policy cleanup — engineering design

[Project overview](README.md) · [Implementation and acceptance](engineering-runbook.md) · [CLI reference](operational-checks.cli.txt) · [Editable diagram](engineering-design.mmd)

**Artifact classification:** Reconstructed from the existing public project account. Diagram relationships and lab examples are not production exports, approved as-built drawings, or proof of execution. Where the source does not establish exact topology, values or results, the example is explicitly illustrative.

## Logical architecture

```mermaid
flowchart TD
INV["Effective policy inventory and traffic observations"] --> GROUP["Group by device group, policy type and ownership"]
GROUP --> DEF["Canonical object definitions"]
DEF --> OBJ["Resolve address and service group membership"]
OBJ --> PROFILE["Reconcile profile and tag references"]
PROFILE --> POL["Security, NAT, PBF and decryption references"]
POL --> PREVIEW["Ordered merge or replace plan with scope preview"]
PREVIEW --> VALID["Candidate validation and reference check"]
VALID --> PUSH["Approved scoped commit and push"]
PUSH --> MON["Monitor traffic, logs and business reachability"]
MON --> RETIRE["No-hit review, owner approval, disable, later deletion review"]
RETIRE -. "Uncertain counters or dependency: retain and review" .-> GROUP
```

## Scale and evidence

Approximately 2,000 reviewed rules formed a subset of the broader 10,000-rule governance program; about 200 unused rules were disabled in the subset. The 1,008 transcribed commands are listed commands, not measured executions or unique deletions.

## Dependency model

| Object family | Consumer to inspect before change | Risk |
| --- | --- | --- |
| Address/service definition | Address and service groups; security/NAT policy | Broken reference or semantic drift |
| Groups | Nested groups, policies and inherited scopes | Changed effective membership |
| Tags/profiles | Security rules and governance filters | Reduced inspection or lost operational metadata |
| Security rules | Position, application, service, zones, profile, owner | First-match behavior changes |
| NAT/PBF/decryption | Original and translated addresses, policy ordering | Unexpected traffic path |

## Synthetic review example

A broad allow rule with an unrestricted source and destination, no security-profile group and no hit observations is **a candidate for human review**. A zero counter alone is not permission to disable: confirm the observation period, counter reset history, seasonality, fallback and owner. A narrower policy with an identified business owner may be better than an automatic deletion even when traffic is absent.

The supplied original command transcriptions are available in [original scripts](original-scripts/README.md). The new [offline audit demo](offline-rule-audit.md) is independent of those commands: it generates review flags and never connects to a firewall.
