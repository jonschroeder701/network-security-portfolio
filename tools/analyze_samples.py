"""Analyze synthetic cumulative counters; no network or device access."""
import json
import sys
from datetime import datetime


def analyze(document):
    cadence = document['cadence_seconds']
    if not isinstance(cadence, int) or isinstance(cadence, bool) or cadence <= 0:
        raise ValueError('cadence must be a positive integer')
    rows = document['samples']
    if len(rows) < 2:
        raise ValueError('at least two samples required')
    parsed = []
    for row in rows:
        timestamp = datetime.fromisoformat(row['timestamp'].replace('Z', '+00:00'))
        if timestamp.utcoffset() is None:
            raise ValueError('timezone is required')
        for key in ('sent', 'dropped'):
            if not isinstance(row[key], int) or isinstance(row[key], bool) or row[key] < 0:
                raise ValueError('counters must be nonnegative integers')
        parsed.append((timestamp, row))
    intervals = []
    missing = resets = 0
    for (at, a), (bt, b) in zip(parsed, parsed[1:]):
        seconds = (bt - at).total_seconds()
        if seconds <= 0:
            raise ValueError('timestamps must be strictly increasing; duplicates are invalid')
        off_grid = seconds % cadence != 0
        gaps = int(seconds // cadence - 1) if not off_grid else None
        if gaps is not None:
            missing += max(0, gaps)
        reset = b['sent'] < a['sent'] or b['dropped'] < a['dropped']
        resets += int(reset)
        intervals.append({'end': b['timestamp'], 'elapsed_seconds': seconds,
            'missing_grid_samples': max(0, gaps) if gaps is not None else None,
            'off_grid': off_grid, 'counter_reset_or_wrap': reset,
            'sent_per_second': None if reset else (b['sent'] - a['sent']) / seconds,
            'dropped_per_second': None if reset else (b['dropped'] - a['dropped']) / seconds})
    return {'observed_samples': len(rows), 'missing_grid_samples_in_observed_window': missing,
            'reset_or_wrap_intervals': resets, 'intervals': intervals,
            'interpretation': 'Interval estimates only; no interpolation across resets, no production measurement.'}


if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8') as handle:
        print(json.dumps(analyze(json.load(handle)), indent=2))
