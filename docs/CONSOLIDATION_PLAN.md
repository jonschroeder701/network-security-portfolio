# Portfolio consolidation plan — reviewed November 28, 2026

[Home](../README.md) · [All project entries](../projects/README.md) · [Security review](SECURITY_REVIEW.md)

This is a working **consolidation and preservation register**. Four overlapping supplemental case folders were moved into `Archived@/pre-consolidation/`, and unique technical decisions were summarized into their canonical numbered projects. Original files are preserved by Git blob SHA; sensitive raw evidence has **not** been moved into this public archive.

## Current structure

The reviewed `main` tree contains 924 tracked files: 42 numbered professional workstreams, eight additional standalone engineering cases, two older one-page summaries, and a separate Azure lab. These categories overlap and are **not** a count of independent projects. The October evidence ledger is historical; source-status statements should remain dated.

## Canonical entry points

| Purpose | Keep as authoritative | Retire / reduce after review |
| --- | --- | --- |
| Public landing page | `README.md` | `README_work.md` (merge useful sections, then remove) |
| Professional case directory | `projects/README.md` | `projects/engineering-case-studies.md` as a competing index; keep detail temporarily |
| Visitor orientation | The root README + `docs/REVIEW_GUIDE.md` | `START_HERE.md` written for an unuploaded ZIP |
| Azure lab narrative | `projects/AZURE_LAB/README.md` and `DOCS/` | Duplicate summaries only after confirming no lost unique steps |
| Evidence | Per-case concise evidence and accepted validation | Very large raw ledgers/screenshot collections may belong in a separate **private** evidence archive |

## Overlap crosswalk — completed and pending

| Existing pair | Preliminary decision | Reconciliation before move |
| --- | --- | --- |
| `18-sonicwall-fortigate-migration/` ↔ `two-site-firewall-replacement/` | Consolidated into P18; original archived | Confirm sites/scope and the additional interruption/ADVPN evidence |
| `20-container-platform-network-rollout/` ↔ `container-platform-network/` | Consolidated into P20; original archived | Preserve per-origin ingress tests and the CNI ownership boundary |
| `21-storage-application-network/` ↔ `segmented-storage-network/` | Consolidated into P21; original archived | Preserve Layer 2 vs Layer 3 role mapping and endpoint acceptance |
| `17-application-training-lab/` ↔ `field-services-network-lab/` | Consolidated into P17; original archived | Preserve swap tests, class delivery details and FortiAP role caveat |
| `22-application-api-network/` ↔ `application-delivery-waf/` | Related; keep separate pending confirmation | Verify same application/deployment and which WAF incidents belong to each |
| `15-vpn-identity-tenant-migration/` ↔ `remote-access-identity-cutover/` | **Do not merge yet** | P15 says target migration deferred; other case reports four services moved and tested. Could be separate phases or projects |
| `01-firewall-hardware-refresh/` ↔ `palo-alto-datacenter-refresh/` | **Do not merge yet** | P01 identifies PA-3440 replacement targets; older summary says PA-3200 to PA-5400. Dates and zero-downtime claims also differ |
| `14-panorama-cleanup-scripting/` ↔ `firewall-policy-cleanup/` | Related but distinct scopes until reconciled | P14 ~2,000-rule scripted cleanup; older narrative ~10,000 reviewed across a broader effort. Do not add the counts |
| `voice-firewall-discovery/` | Keep as distinct case | Useful log-based reverse engineering; do not bury in generic incident ledger |
| `enterprise-access-and-wireless/` | Keep as distinct case | ClearPass estate scale and Aruba wireless scope are different measures |

## How to condense one numbered case safely

1. Keep `README.md` to the problem, personal contribution, decision, supported outcome, and links.
2. Keep `technical-notes.md` for configurations, dependencies, exact technical detail and source limitations.
3. Keep `runbook.md` for sequence, rollback, validation and operational gates—remove repeated overview prose only.
4. Keep `evidence.md` as a **small curated register**, not a raw customer/service export.
5. Prefer a rendered `architecture.svg` plus one editable source (`.mmd` **or** `.dot`) per drawing, unless both are intentionally maintained.
6. Defer deletion of `documentation.md` and redundant diagram formats until file links, tool inputs, and unique prose have been checked.
7. Never promote a planned/assigned change to a completed deployment solely because time passed.

## Project-specific repairs before consolidation

- Repair Azure capitalization/path mismatches; the imported content uses `ARCHITECTURE/`, `DOCS/`, `EVIDENCE/` and `SCRIPTS/`.
- Add an Azure validation entry point and evidence publication rules.
- Index P42 properly. The older project directory table stops at P41.
- Root README must no longer claim there are only two projects or that **no** screenshots exist.
- Rewrite publication instructions that still say the GitHub repository has not yet been created.
- Do not treat historical professional evidence as permission to disclose private employers, customers, IP addresses, raw logs or source configurations.

## Completed and remaining phases

**Phase 1 — Navigation: COMPLETED in the consolidation PR.** The root README, project index, Azure lab links, validation summary and evidence guidance were updated.  
**Phase 2 — Privacy:** audit screenshots, JSON/CSV, CLI transcriptions, Word/PDF metadata and Git history; rotate any exposed live secrets.  
**Phase 3 — Deduplication: PARTIAL.** Four strong overlap pairs were moved to the public archive and unique points incorporated. P01/P15/P22/P14 distinctions remain unresolved and were intentionally left untouched.  
**Phase 4 — Archive:** move non-public raw evidence to a **separate private repository or local archive** rather than a hidden subfolder of this public repository. Remove redundant public copies only after review and proper history remediation.  
**Phase 5 — Validation:** test links, diagrams, examples and public navigation using a signed-out browser.

This pass does **not** rewrite Git history or move sensitive Azure exports into `Archived@`. Archival inside a public repository **does not** sanitize information; private storage and history remediation require a separate security workflow.
