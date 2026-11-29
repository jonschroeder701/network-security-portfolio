# Archived@ — Pre-consolidation snapshots

[Current portfolio](../README.md) · [Consolidation register](../docs/CONSOLIDATION_PLAN.md)

This folder preserves the **original Git blob bytes** of every existing file changed, replaced, or removed during the portfolio consolidation, including the first draft navigation changes. Paths underneath `pre-consolidation/` match the originals before restructuring. The archive is a historical reference, **not** the active portfolio entry point.

**Security warning:** This directory is part of a **public repository** and is equally public. It contains only existing public documentation and supplemental synthetic examples handled in this pass. Unredacted Azure screenshots, exports and a Git history backup were added **only in authenticated, strongly encrypted form** under [azure-originals-encrypted](azure-originals-encrypted/README.md). Their decryption key is held outside GitHub. Do not add readable credential-bearing content to this public folder; historical GitHub references still require cleanup.

The archive is intentionally a byte-for-byte snapshot. Some relative links within old documentation may point to original locations; use the [active project index](../projects/README.md) for current navigation.

- [Exact path and blob manifest](ARCHIVE_MANIFEST.md)
- [Former two-site firewall case](pre-consolidation/projects/two-site-firewall-replacement/README.md)
- [Former container-platform case](pre-consolidation/projects/container-platform-network/README.md)
- [Former segmented storage case](pre-consolidation/projects/segmented-storage-network/README.md)
- [Former field-services training case](pre-consolidation/projects/field-services-network-lab/README.md)

Original file paths are retained as nested archive paths; no content was summarized away in these copies.

## November 2026 project reconciliation

[Project correction archive and SHA manifest](reconciliation-2026-11-29/ARCHIVE_MANIFEST.md) preserves original versions of documents replaced after the owner clarified hardware refreshes, identity migration completion, policy cleanup scope, and separate application deliveries. This is a **public** archive; sensitive raw Azure exports are not stored here.

## Post-sanitization recovery note

The original Azure images and exports, plus the previous Git history bundle, are preserved in the [encrypted archive](azure-originals-encrypted/README.md) requiring the owner's separately held private key. The public `main` history now has a new clean root commit. Older GitHub pull-request refs can still reference previous versions; see the [security status](../docs/SECURITY_REVIEW.md). The original plaintext source collection was **not** reintroduced into this public archive.


## November 2026 folder organization

[Original files and SHA-256 manifest](organization-2026-11-29/ARCHIVE_MANIFEST.md) preserve every tracked file modified, moved or removed during the numbered-folder link repair and shared-resources consolidation. These copies were already public documentation and synthetic examples; no unredacted Azure exports were added.
