"""Analyze fictional, synchronized logging counters offline."""
import argparse
import json
from pathlib import Path

def number(snapshot, key):
    value = snapshot[key]
    if type(value) is not int or value < 0:
        raise ValueError(f"{key} must be a nonnegative integer")
    return value

def interval(pair, counters):
    start, end = pair["start"], pair["end"]
    if not isinstance(start["epoch"], str) or not start["epoch"] or start["epoch"] != end["epoch"]:
        raise ValueError("counter epoch changed or missing")
    bounds = (number(start, "time_s"), number(end, "time_s"))
    if bounds[1] <= bounds[0]:
        raise ValueError("nonpositive interval")
    delta = {k: number(end, k) - number(start, k) for k in counters}
    if min(delta.values()) < 0:
        raise ValueError("counter decreased; reset or rollover requires a new baseline")
    return bounds, delta

def analyze(data):
    sb, s = interval(data["sender"], ("intake", "sent", "dropped"))
    rb, r = interval(data["receiver"], ("received",))
    if sb != rb:
        raise ValueError("sender and receiver intervals are not aligned")
    seconds = sb[1] - sb[0]
    queue = number(data["sender"]["end"], "queue") - number(data["sender"]["start"], "queue")
    counts = dict(s, **r)
    return {
        "duration_seconds": seconds,
        "rates_per_second": {k: v / seconds for k, v in counts.items()},
        "queue_delta": queue,
        "simplified_accounting_residual": s["intake"] - s["sent"] - s["dropped"] - queue,
        "sender_minus_receiver": s["sent"] - r["received"],
        "interpretation": "Review buffering, record semantics and receiver/index evidence; gap is not proven loss.",
    }

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("fixture", type=Path)
    args = p.parse_args()
    try:
        print(json.dumps(analyze(json.loads(args.fixture.read_text(encoding="utf-8"))), indent=2))
    except (ValueError, KeyError, TypeError) as exc:
        p.exit(2, f"Invalid measurement: {exc}\n")

if __name__ == "__main__":
    main()
