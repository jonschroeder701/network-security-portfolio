# Azure lab evidence: publication rules

[Lab overview](../README.md) · [Documentation](../DOCS/README.md) · [Security review](../../../docs/SECURITY_REVIEW.md)

The `EVIDENCE/` tree contains **304 screenshots in the Azure project overall**, plus selected CLI exports, diagrams, worksheets and design documents. Folder presence is **not** a security review or a certification of a successful test.

## Publication status

These are historical lab artifacts. Some images and exports expose actual Azure subscription/tenant identifiers, billing metadata, account details, resource IDs and public IP addresses. Before highlighting, reusing, or distributing them, inspect the pixels and embedded text. Do **not** assume that a generic `.gitignore` affects files already committed to Git history.

## Curated evidence approach

For each lab topic, retain a small set of images demonstrating: (1) configuration or baseline, (2) observable test, (3) restoration or final state. Prefer clear screenshots with descriptive captions over long sequences of nearly identical CLI output. Crop unrelated browser tabs/account chrome; irreversibly redact account, subscription, tenant, email, billing, public endpoint and credential details. Preserve technical fields such as *private* test CIDRs, routes, rules, test results and host roles where useful.

Never publish real private keys, tokens, connection strings, unredacted authentication claims or customer/employer material. If a secret is discovered, revoke or rotate it immediately and assess Git history as a separate cleanup task.

## Evidence limitations

- A screenshot of successful provisioning is not an application acceptance test.
- A connected BGP control plane does not prove an absent remote workload is reachable.
- An Azure `what-if` result is a preview, not proof of a completed change.
- A successful HTTP test does not prove production hardening or HA.
- Day 10 hybrid integration is conceptual unless a separate implementation is explicitly documented.

Avoid using the raw evidence directory as the primary landing page. The [validation summary](../DOCS/validation.md) and [architecture](../DOCS/architecture.md) are the recommended reviewer entry points.
