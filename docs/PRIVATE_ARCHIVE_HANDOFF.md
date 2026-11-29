# Private Archived@ backup — setup and handoff

[Portfolio](../README.md) · [Security review](SECURITY_REVIEW.md) · [Existing PUBLIC archive](../Archived@/README.md)

**Decision (November 2026):** Publish only a curated, sanitized set of Azure lab screenshots and supporting evidence. Preserve the original 304-image collection and other raw source files in an independent **private backup**. The owner also authorized moving the former public `Archived@` snapshots into that private location.

## Current blocker

GitHub does not offer private subdirectories within a public repository. The current `Archived@/` folder is therefore still public. The currently connected GitHub integration has read/write access to the public portfolio but does **not** expose a new-repository creation action or an existing accessible private backup repository. A private backup cannot be claimed complete.

## Minimal owner setup

1. In GitHub, create a new repository under your account, e.g. `network-security-portfolio-private-archive`, with visibility **Private**. Do not initialize it with a public fork.
2. Make sure the ChatGPT GitHub integration has access to the new private repository (grant only this repository where possible). Private repository access via the integration may require separate authorization.
3. Preserve the full existing repository, its `Archived@/` tree, every original Azure screenshot and raw exported document, and a record of the pre-cleanup Git history **in the private destination** before changing the public originals.
4. Verify the private copy by file count, important SHA/hash spot checks, and opening representative images/Office/PDF materials. If the integration cannot transfer binaries, use GitHub Desktop/Windows Explorer to copy files between local clones.
5. Only then replace public screenshots with selectively redacted versions, remove unnecessary raw exports from the current public tree, and assess a reviewed history rewrite for previously exposed information.

## Rules

- **Never** copy raw sensitive material into a public `Archived@` folder.
- A private GitHub repository or encrypted offline backup protects future access; it does not erase historical public forks, clones, caches or commit references.
- A GitHub Actions pass checks documentation/program behavior, not the 304 screenshot pixels or historical credential exposure.
- Keep publication-ready figures narrow: a topology, selected configuration, an actual end-to-end test, a documented failure and recovery, and resource cleanup evidence per relevant module.

**Status:** Permission obtained; private destination creation and transfer **not yet completed**.
