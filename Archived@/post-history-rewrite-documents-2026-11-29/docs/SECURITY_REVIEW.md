# Azure evidence security review and publication status

[Portfolio](../README.md) · [Azure lab](../projects/AZURE_LAB/README.md) · [Public evidence](../projects/AZURE_LAB/PUBLIC_EVIDENCE/README.md) · [Encrypted backup](../Archived@/azure-originals-encrypted/README.md)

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
2. Review the [four curated screenshots](../projects/AZURE_LAB/PUBLIC_EVIDENCE/README.md) without signing in; verify no account identity, tenant, subscription, access token or billing data is visible.
3. Remove exposure through public branch history with a verified fresh-root rewrite only after the original history bundle is safely encrypted and recoverable.
4. Inspect GitHub pull request refs and any distributed forks/caches; contact GitHub Support for inaccessible refs/cached object removal when warranted.
5. If any active credential is identified, revoke or rotate it. Rewrite/redaction alone does not invalidate a compromised secret.

The historical source inventory and author-confirmed technical outcomes remain preserved in the encrypted backup; the selected public evidence remains useful for technical interviews without exposing the raw screenshot collection.
