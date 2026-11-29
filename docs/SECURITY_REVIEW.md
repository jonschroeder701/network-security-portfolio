# Public repository privacy and security review — November 28, 2026

[Portfolio home](../README.md) · [Azure evidence handling](../projects/AZURE_LAB/EVIDENCE/README.md) · [Sanitization methodology](SANITIZATION.md)

**Status: review in progress.** This is a risk register of observed and likely review targets, not a claim that every file or historical commit has been inspected.

## Confirmed exposures requiring review

| Location | Confirmed concern | Recommended action |
| --- | --- | --- |
| `projects/AZURE_LAB/EVIDENCE/LAB 01 - BASIC ACCOUNT SETUP/AZURE_LAB_ACCOUNT_SUBSCRIPTION_INFO.png` | Actual subscription and tenant identifiers visible in screenshot | Replace with a permanently redacted copy or omit the screenshot |
| Azure lab screenshots involving subscription/budget/billing/account headers | Some earlier sampled images displayed account or billing identifiers and email addresses | Recheck the current images individually; crop/redact and verify pixel data |
| `projects/AZURE_LAB/EVIDENCE/LAB 09 - VPN GATEWAY/DAY_9_VPN_GATEWAY_EVIDENCE/` | Exported gateway JSON in the reviewed lab includes real subscription resource paths and public tunnel endpoint addresses | Publish fictionalized examples or a bounded sanitized field set; retain raw exports outside public Git |
| Large professional evidence indexes and CLI transcriptions | High metadata volume and potential linkability; not all files independently re-audited | Review for site/tenant/customer names, real IPs, ticket IDs, secrets and sensitive topology before endorsement |

Azure subscription or tenant identifiers are **not by themselves authentication secrets**, but expose unnecessary account metadata. An exposed *active* key, token, private key, secret or authentication credential requires immediate revocation/rotation.

## Order of operations

1. Consider temporarily private visibility during the cleanup window; recognize earlier public clones may persist.
2. Back up the complete current repository and record commit/branch refs.
3. Review **current files** (pixels, binary metadata, text exports, source code and generated diagrams).
4. Remove or permanently redact identifiable data in the working tree. Never rely on `.gitignore` to remove tracked files.
5. Independently inspect **old commits, branches, pull-request references, tags and forks** for historical versions. Simple deletion or replacement on `main` does not sanitize history.
6. If rewriting history is warranted, use a reviewed `git-filter-repo` plan in a fresh clone, coordinate force-push implications, and follow GitHub's sensitive-data removal guidance.
7. Re-clone/test as needed; inspect with signed-out access and secret scanning. Do not assert complete eradication of already distributed public copies.

## Publishing rules

- Keep test-only RFC1918 lab topology where helpful; mask real subscription/tenant identifiers and actual public service endpoints.
- Preserve explicit distinctions between observed result, planned work, original source and newly reconstructed demonstration.
- Publish one selected sanitized image per meaningful result rather than dozens of console-page fragments.
- Keep raw employer/customer exports, original secret-bearing artifacts and real-to-fictional mapping tables out of the public repository.
- Review user/account header data, personal browser tabs, filenames, PDFs, Office metadata, and image embedded text as well as CLI output.

**Not performed by this change:** no source screenshots edited, exports removed, Git history rewritten, accounts changed, tokens rotated or security settings modified.

## Public archive warning

`Archived@/` is **public** because this repository is public. It holds only prior versions of the currently public **documentation and synthetic supplemental case-study assets** changed or removed by the consolidation. No raw Azure screenshots, credential-bearing exports or prior sensitive Git history were intentionally added to the archive. Do **not** move unredacted files there to “hide” them; old commits remain accessible until Git history is separately remediated.

## Approved preservation model
The owner has approved **a curated, sanitized public Azure evidence set**, with the complete unredacted collection preserved separately and privately. The owner also prefers to move the `Archived@` backup into a separate **private** backup location. **A directory inside a public GitHub repository is public:** do not transfer the current archive or sensitive originals into new public Git paths while working toward the private backup.

The connected GitHub integration currently exposes only the existing public portfolio repository and does not provide an action to create a new private repository. No private archive has been created, no full raw-evidence backup is verified, and the public `Archived@` remains public. Use the [private-backup handoff](PRIVATE_ARCHIVE_HANDOFF.md) and verify a complete backup before deleting/redacting existing raw evidence or rewriting history.
