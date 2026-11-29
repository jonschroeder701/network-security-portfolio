# Publishing and maintaining the portfolio

The deliverable is a complete documentation repository folder. No GitHub account, repository URL or remote was supplied, and this build has not published anything.

## First upload

Review START_HERE.md and the featured cases. Choose a repository name and desired visibility. Add your public biography only if desired. Choose a license for material you have authority to license; no license is silently applied here. Keep source inventory/export files outside the public tree.

From the extracted repository directory, run the offline checks documented in the root README. A local Git sequence, after installing/configuring Git, is:

```bash
git init
git add .
git diff --cached --stat
git diff --cached
git commit -m "Add sanitized network engineering portfolio"
```

Then connect the repository you create on GitHub using its supplied remote instructions and push the reviewed commit. No placeholder remote or credentials are included. The `.github/workflows/validate.yml` workflow is optional; it validates documentation and offline examples on pushes and pull requests with read-only repository permissions.

## Ongoing updates

Update a project's current outcome only when new evidence supports the same scope. Keep old failures/checkpoints in its notes. Add original scripts only after removing secrets and private identifiers, documenting authorship and testing against a synthetic fixture. Keep proposed, executed and accepted stages separate.

If a case becomes large enough to stand alone, move it into a dedicated repository with its own overview, dependency/version notes, examples, tests and license choice. Keep this portfolio as the central index. A single well-explained repository is sufficient to begin.
