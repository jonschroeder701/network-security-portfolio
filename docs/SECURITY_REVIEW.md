# Azure evidence security review and publication status

[Portfolio](../README.md) · [Azure lab](../projects/01-AZURE_LAB/README.md) · [Public evidence](../projects/01-AZURE_LAB/PUBLIC_EVIDENCE/README.md) · [Encrypted backup](../Archived@/azure-originals-encrypted/README.md)

## Current-tree sanitization — November 29, 2026

An automated, guarded GitHub Actions job reviewed the repository's baseline file inventory, generated and checked a ZIP containing the **original 349 Azure files** plus a pre-cleanup Git history bundle, then wrapped it with a randomly generated AES-256-GCM key encrypted under an RSA-3072 public key (OAEP-SHA256). The corresponding **private key is not stored in GitHub**. The process checked ZIP integrity and authenticated ciphertext, and recorded a SHA-256 digest of the encrypted payload.

The active public evidence folder was reduced from **303 raw evidence screenshots** and 12 other source artifacts (plus one architecture screenshot outside the evidence folder) to explanatory Markdown and Bicep source, with **four independently selected, re-encoded PNG screenshots** under `PUBLIC_EVIDENCE/`. Original image metadata was not retained in these new copies; shell prompt identifiers were obscured. These four are a curated illustration of verified lab checkpoints, **not** a claim that each of the 304 original screenshots was independently safe for unredacted redistribution.

### Security boundaries

- Account/subscription IDs, billing details, emails, public endpoints and authentication-related claims were present in the older public evidence. A subscription ID is not by itself a credential, but is unnecessary for this portfolio.
- The encrypted original archive lives **inside a public GitHub repository**: confidentiality rests on encryption and the owner's separate private key, not a private GitHub folder. Never add the decryption key or extracted originals to this repository.
- The prior public commit history, cached views, pull request references and third-party forks/clones may remain accessible even after file removal and history rewriting. GitHub Support may need to purge internal PR refs and cache entries.
- A successful GitHub Actions check validates bounded repository rules, **not** every text string, archive object, file's metadata, every public fork or the absence of exposed active credentials.

## Verification and next steps

1. Check the [encrypted archive manifest](../Archived@/azure-originals-encrypted/manifest.json), its ciphertext SHA-256 digest and the privately held decryption key.
2. Review the [four curated screenshots](../projects/01-AZURE_LAB/PUBLIC_EVIDENCE/README.md) without signing in; verify no account identity, tenant, subscription, access token or billing data is visible.
3. **Completed:** replaced `main` with a new root commit after verifying the encrypted archive. The active branch history no longer reaches the original Azure screenshots.
4. **Pending GitHub Support:** prior pull-request references and some historical SHA-based URLs are still accessible. Ask GitHub Support whether it can dereference the affected PRs and purge cached objects. See [GitHub support handoff](GITHUB_SUPPORT_PURGE.md).
5. If any active credential is identified, revoke or rotate it. Rewrite/redaction alone does not invalidate a compromised secret.

The historical source inventory and author-confirmed technical outcomes remain preserved in the encrypted backup; the selected public evidence remains useful for technical interviews without exposing the raw screenshot collection.

## Verified post-rewrite status — November 29, 2026

The public `main` ref now points to root commit `c6ac0a94a80c844a4524abef9bcf8b8e3186ff02`, with **zero parents**. Its tree SHA matches the previously validated sanitized merge tree, so the rewrite did not discard any files from that sanitized release. All three obsolete feature branches and the one-time rewrite branch were deleted. GitHub reports one remaining ordinary branch (`main`) and no repository forks at the time checked.

**Still accessible:** GitHub's internal, read-only `refs/pull/1/head`, `refs/pull/2/head`, and `refs/pull/3/head` continue referencing older commits. At least one pre-rewrite commit was independently retrievable by SHA after the rewrite. These records may still expose original screenshots and are **not** erased by rewriting `main`. [GitHub's official guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) explains that GitHub Support may dereference affected PRs, run server-side garbage collection, and purge cached views in qualifying cases. Support determines eligibility; we have not submitted a support request.

No new raw screenshots or private decryption keys were added to the publicly accessible current tree. Historical off-platform copies/clones remain outside repository-owner control.
