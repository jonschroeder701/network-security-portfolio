"""Read-only synthetic rule review. No network access or configuration mutation."""
import argparse
import json
from pathlib import Path

def review(document):
    results = []
    for rule in document["rules"]:
        if not rule["enabled"]:
            continue
        flags = []
        for field in ("source", "destination", "applications", "services"):
            if "any" in rule[field]:
                flags.append("broad-" + field)
        if not rule["profiles"]:
            flags.append("inspection-review")
        if not rule.get("owner"):
            flags.append("owner-review")
        if rule["hits"] == 0:
            if rule["counter_reset_known"] and rule["observation_days"] >= 100:
                flags.append("unused-candidate-owner-review")
            else:
                flags.append("insufficient-usage-evidence")
        if flags:
            results.append({"id": rule["id"], "flags": flags, "action": "manual-review-only"})
    return results

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    args = parser.parse_args()
    print(json.dumps(review(json.loads(args.inventory.read_text(encoding="utf-8"))), indent=2))

if __name__ == "__main__":
    main()
