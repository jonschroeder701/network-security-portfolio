# Publishing and maintaining this GitHub portfolio

[Portfolio](../README.md) · [Consolidation register](CONSOLIDATION_PLAN.md) · [Security review](SECURITY_REVIEW.md) · [Archive](../Archived@/README.md)

This is the **existing public repository** `jonschroeder701/network-security-portfolio`—not an unuploaded starter ZIP. The root `README.md` is the hiring-manager entry point; `projects/README.md` indexes the numbered projects, archived overlap cases and personal Azure lab.

## Safe update workflow

1. Work in a **feature branch**, not by force-pushing `main`.
2. Audit changes for account IDs, credential material, internal hostnames, proprietary infrastructure descriptions, personal information and actual public endpoints.
3. For files being **changed or removed**, preserve the original under `Archived@/pre-consolidation/<original-relative-path>` **only if it is already safe for public release**. Preserve Git blob bytes when possible. `Archived@` is public; sensitive originals belong in a **separate private backup** instead.
4. Update links, diagrams and documentation indexes as part of the same change.
5. Review the diff, link destinations, security alerts and CI before merging.
6. Use a signed-out browser to verify the intended public-facing documents and navigation.

## Scope and provenance

Original work, synthetic examples, and retrospective reconstructed runbooks must stay distinguishable. A planning artifact is not a completed production rollout; successful network connectivity is not full application or identity acceptance. Preserve original caveats and evidence boundaries.

Do not publish raw employer source configurations, credential-bearing logs, identity claims, billing details, original ticket IDs or a real-to-fictional mapping key. Account and subscription GUIDs are not normally authentication secrets, but have no place in a curated portfolio screenshot unless deliberately cleared for release.

## Git history and sensitive data

Replacing or deleting a file does **not** remove its older commits, forks or external clones. If a genuinely active credential is found, **revoke or rotate it immediately**. Make the repository private during work if practical, but remember previous copies may already exist. If necessary, plan a reviewed `git-filter-repo` history rewrite, verify all branches/tags and follow GitHub's sensitive-data removal guidance. Never store unredacted originals in a public `Archived@` folder.

## Maintenance

When two portfolios describe the same project, transfer distinctive design decisions, diagrams, tests and acceptance limitations into the canonical numbered project before archiving the supplemental case. Leave unresolved factual conflicts separate and documented rather than silently reconciling them. Professional case studies and personal labs must remain clearly labeled.
