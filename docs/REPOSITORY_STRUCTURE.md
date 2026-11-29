# Repository navigation and folder-number crosswalk

[Portfolio](../README.md) · [All 50 numbered folders](../projects/README.md) · [Shared resources](../resources/README.md)

## Root structure

| Location | Responsibility |
| --- | --- |
| `README.md` | Portfolio landing page and selected technical highlights |
| `CONTRIBUTING.md` | Contributor and publication guidelines |
| `portfolio-manifest.json` | Machine-readable register of the **42 historical P01–P42** workstream IDs |
| `.gitignore` | Local secret, packet-capture, Python and temporary upload exclusion rules |
| [`projects/`](../projects/README.md) | 50 displayed project/lab folders, numbered 01–50 |
| [`docs/`](README.md) | Reading guide, skills index, statuses, technical attribution and security guidance |
| [`evidence/`](../evidence/README.md) | Historical 439-record change ledger and monthly supporting record descriptions |
| [`resources/`](../resources/README.md) | Shared synthetic examples, reusable templates, reference diagrams, and PDF atlas |
| [`tests/`](../tests/README.md) / [`tools/`](../tools/README.md) | Versioned offline validation, fixture tests, PAC checks and archive recovery |
| [`Archived@/`](../Archived@/README.md) | Previous public documentation versions and encrypted original Azure evidence |

## Numbering versus historical evidence labels

The **directory number** controls GitHub's alphabetical presentation. Historical `Pxx` labels in the ledger refer to their original workstream IDs. For example: `03-firewall-hardware-refresh` is source P01, `08-management-plane-migration` is source P03, and `43-prisma-egress-api` is source P08. The personal Azure lab is now displayed at `01-AZURE_LAB` but does not have a historical P01 source ID.

The catalog contains **50 folders**, including separate project narratives and supporting workstreams. It does not represent 50 separately completed deployments. The source manifest's 42 IDs and 439 evidence records were not renumbered.

## Why some root folders remain separate

- `docs/` contains reader-facing explanation; `evidence/` contains the historical record and data. Combining them would obscure evidence lineage.
- `tools/` and `tests/` remain at root because they are executable, interdependent developer assets consumed by GitHub Actions.
- Diagram sources and reusable document templates now share `resources/`. Project-specific network diagrams stay in their own projects to preserve local explanations and validation.
- The public `Archived@/` is **not private**; unredacted Azure source was preserved only as authenticated encrypted ciphertext with the recovery key outside GitHub.

## GitHub Desktop workflow

This organizational change uses **normal commits and a pull request**. It does **not** rewrite history or require re-cloning a clean, already up-to-date local repository. After changes merge, use **Fetch origin**, then **Pull origin** to bring the files and folder moves down. Avoid merging an older local clone that predates the previous Git history rewrite.
