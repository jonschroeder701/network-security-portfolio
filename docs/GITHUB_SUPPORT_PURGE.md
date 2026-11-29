# GitHub Support handoff — old PR history still references raw Azure evidence

[Portfolio home](../README.md) · [Security status](SECURITY_REVIEW.md)

## What the owner has already done

- Reduced the active public Azure evidence from 304 original PNGs and raw JSON/Office/PDF/CSV exports to **four curated and sanitized PNGs** plus technical notes and Bicep source.
- Stored original source bytes and a pre-cleanup Git history bundle inside an authenticated **AES-256-GCM / RSA-OAEP encrypted archive** in `Archived@/`, with the private key held separately.
- Replaced `main` with a new sanitized root commit and deleted all obsolete ordinary branches.
- Confirmed that the new `main` contains the same file tree as the validated sanitized version, and that repository metadata reports zero forks at the time of verification.

## Remaining GitHub-managed references

As of November 29, 2026, these internal **read-only PR refs** remained:

- `refs/pull/1/head`
- `refs/pull/2/head`
- `refs/pull/3/head`

They refer to older commits containing previously published Azure evidence, including screenshots exposing tenant/subscription identifiers, account headers, and historical cloud metadata. Some original historical commits also remained addressable by SHA even though they are no longer part of current `main`.

## Owner follow-up through GitHub Support

Open [GitHub Support](https://support.github.com/) and ask for a sensitive-data-removal review. Provide the repository name `jonschroeder701/network-security-portfolio`, affected pull requests **#1, #2, #3**, and the explanation that ordinary branches were replaced/deleted, but historical internal PR refs and cached objects still reference original unredacted Azure screenshots. Ask whether GitHub can dereference affected PRs, run server-side garbage collection, and invalidate cached views.

**GitHub Support decides eligibility.** It may not remove non-secret account identifiers or content where the risk is mitigable by rotating credentials. Do not describe the repository as fully purged until Support confirms the remaining refs and caches were addressed.

If old content contained live credentials, rotate or revoke them promptly: Git history surgery does not invalidate a copied secret. Independent clones and off-platform downloads cannot be remotely recalled. Re-clone any GitHub Desktop copy created from the pre-rewrite history to avoid reintroducing old commits.
