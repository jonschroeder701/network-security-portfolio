# Enterprise firewall governance — engineering design

[Project overview](README.md) · [Implementation and acceptance](engineering-runbook.md) · [CLI reference](operational-checks.cli.txt) · [Editable diagram](engineering-design.mmd)

**Artifact classification:** Reconstructed from the existing public project account. Diagram relationships and lab examples are not production exports, approved as-built drawings, or proof of execution. Where the source does not establish exact topology, values or results, the example is explicitly illustrative.

## Logical architecture

```mermaid
flowchart TD
SCOPE["Broad rule inventory"] --> BASE["Owner, effective scope, traffic and observation baseline"]
BASE --> CAT["Classify duplicate, broad, stale or inspection gap"]
CAT --> OBJECT["Object normalization and dependency review"]
CAT --> POLICY["Application, service, source and destination refinement"]
OBJECT --> REVIEW["Peer and business-owner review"]
POLICY --> REVIEW
REVIEW --> CHANGE["Approved scoped remediation"]
CHANGE --> VERIFY["Effective policy and traffic validation"]
VERIFY --> GOVERN["Recurring governance and documented exceptions"]
GOVERN --> DISABLE["Staged retirement only after owner review"]
DISABLE -. "Unexpected traffic or evidence gap" .-> BASE
```

## Program scope

Approximately 10,000 rules reviewed, hundreds remediated. The 2,000-rule scripted effort described in [P14](../14-panorama-cleanup-scripting/README.md) is included in this population, not added to it.

## Policy review design

| Review dimension | Desired evidence | Proposed remediation category |
| --- | --- | --- |
| Source/destination | Intended endpoint or network scope | Replace unnecessarily broad access with justified objects |
| Application/service | Real application and protocol contract | Align App-ID and service, after dependency testing |
| Inspection | Approved security profile baseline | Address documented missing inspection |
| Duplicate objects | Equivalent value and compatible scope | Reconcile references before object removal |
| Unused candidates | Counter history, reset baseline and owner | Retain, disable under approved change or later deletion review |
| Exceptions | Owner, risk rationale, expiry/review | Document rather than silently normalize |

This is a methodology reconstruction, not an invented rule-reduction percentage. The actual program outcome is aggregate; per-rule identifiers and proprietary policies are not supplied.

## Worked fictional before/after

| Field | Review candidate | Example target intent |
| --- | --- | --- |
| Source | any | Authorized application client group |
| Destination | any | Named application service |
| Application | any | Verified application identity |
| Service | any | Approved application service |
| Inspection | Unassigned | Approved profile group |

Do not implement this as an automatic replacement; dependencies, encrypted application behavior, service defaults and policy ordering require validation. See the [offline demonstration](../14-panorama-cleanup-scripting/offline-rule-audit.md).
