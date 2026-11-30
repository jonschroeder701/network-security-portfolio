"""Conservative offline maintenance readiness worksheet, not ISSU certification."""
import argparse
import json
from pathlib import Path

REQUIRED = ("platform_path_reviewed", "image_hash_verified", "console_recovery_ready",
            "peer_link_healthy", "keepalive_healthy", "consistency_reviewed",
            "installer_impact_reviewed", "service_baseline_captured")

def review(data):
    checks = data["checks"]
    baseline, current = data["baseline_channels"], data["candidate_channels"]
    if not baseline or not all(v in ("up", "down") for v in baseline.values()):
        raise ValueError("baseline must contain known channel states")
    if not all(v in ("up", "down") for v in current.values()):
        raise ValueError("candidate has invalid channel states")
    missing = sorted(k for k in REQUIRED if checks.get(k) is not True)
    unknown = sorted(set(baseline) - set(current))
    regressions = sorted(k for k, v in baseline.items() if v == "up" and current.get(k) == "down")
    known_down = sorted(k for k, v in baseline.items() if v == "down" and current.get(k) == "down")
    return {"decision": "HOLD" if missing or unknown or regressions else "REVIEW-REQUIRED",
            "failed_or_unknown_checks": missing, "missing_channel_observations": unknown,
            "new_channel_regressions": regressions, "unchanged_baseline_down": known_down,
            "note": "Never authorizes a live change or establishes ISSU support."}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("fixture", type=Path)
    args = p.parse_args()
    try:
        print(json.dumps(review(json.loads(args.fixture.read_text(encoding="utf-8"))), indent=2))
    except (ValueError, KeyError, TypeError) as exc:
        p.exit(2, f"Invalid fixture: {exc}\n")

if __name__ == "__main__":
    main()
