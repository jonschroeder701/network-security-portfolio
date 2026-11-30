# Offline rule-review demonstration

This newly authored Python example uses [fictional input](synthetic-rule-inventory.json) to flag broad matching, missing inspection, absent owners and zero-hit observations. It is not the production Expedition script, a PAN-OS config parser, or a rule-remediation engine. It never connects to a device, generates changes or disables rules.

From the repository root:

```bash
python projects/14-panorama-cleanup-scripting/offline-rule-audit.py projects/14-panorama-cleanup-scripting/synthetic-rule-inventory.json
python -m unittest discover -s tests -v
```

| Synthetic record | Expected behavior |
| --- | --- |
| demo-broad | Flags broad fields, inspection and owner review, insufficient usage evidence |
| demo-scoped | No review flags under this limited model |
| demo-unused | Candidate for manual owner review, never automatic disable |
| demo-disabled | Not evaluated as an enabled rule |

The 100-day illustrative threshold reflects one documented project review window; change it only as an explicit lab policy choice. Real review requires effective ordering, inheritance, counter-reset timestamps, business dependencies and approval. The companion test exercises the four fictional records. [Design](engineering-design.md) · [Original script provenance](original-scripts/README.md).
