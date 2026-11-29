# Recovering the encrypted Azure source archive

[Portfolio](../README.md) · [Archive overview](../Archived@/README.md) · [Archive metadata](../Archived@/azure-originals-encrypted/manifest.json)

## Encryption-based preservation

The original Azure evidence was preserved in an **encrypted** archive under `Archived@/azure-originals-encrypted/`, rather than placing raw source screenshots into an ordinary public archive. The encrypted bundle includes **349 original Azure lab files**, among them **304 PNG screenshots**, plus an original Git history bundle. All original Azure files are included with SHA-256 checksums in the protected ZIP.

**Important:** GitHub does not offer private subfolders. This `Archived@` path is public, but the original data inside the `.aesgcm` file is encrypted with AES-256-GCM; the random content key is wrapped using the owner's RSA-3072 public key. The RSA **private key was delivered separately via ChatGPT** and must be downloaded and stored securely, outside GitHub. Losing it may make recovery impossible.

## Restore privately

Install Python and `cryptography`, download the encrypted archive and separately retained private key, then run:

```bash
python tools/decrypt_azure_archive.py \
  --key /secure/location/azure_archive_private_key.pem \
  --archive Archived@/azure-originals-encrypted/azure-originals-and-history.zip.aesgcm \
  --output /secure/private/location/azure-originals.zip
```

Extract the restored ZIP into **private storage only**, verify the checksum list, and do not push its contents back into the public portfolio.

This archive deliberately retains the original pre-cleanup Git objects and file bytes for recovery. It does **not** remove copies already acquired by third parties or historical GitHub PR/cached references. Those require a history cleanup and possibly GitHub Support. This is encrypted preservation in a public repository; a truly private GitHub repository or offline encrypted backup remains an additional recommended storage option.

## Post-rewrite recovery note

The active `main` history was replaced with a clean-root commit on November 29, 2026, after the encrypted original-source archive was verified. Old ordinary feature branches were removed, but GitHub's read-only PR refs for #1, #2, and #3 still point to older commits. This means some historical screenshots may still be retrievable until GitHub Support evaluates their removal. The [Support handoff](GITHUB_SUPPORT_PURGE.md) details those remaining references. Users with a GitHub Desktop clone of the old history should **re-clone** rather than merging the old branch into sanitized `main`.
