"""Read coded delivery cycles as JSON Lines on stdin. Emit only grouped bands."""

import json
import sys
from collections import defaultdict

MIN_CYCLES = 5
APPROACHES = ("A", "B", "C", "D", "unknown")
REQUIRED = {"approach", "features"}
SHARES = ("prior", "ai_attributed", "corrected", "accepted", "verified")
RATES = ("corrections", "repair_turns", "clarifications", "redirections",
         "interventions", "tokens", "person_minutes", "charge_cents")
FIELDS = REQUIRED | set(SHARES + RATES) | {"requested"}


def unique_fields(pairs):
    row = dict(pairs)
    if len(row) != len(pairs):
        raise ValueError
    return row


def validate(row):
    if not isinstance(row, dict) or not REQUIRED <= row.keys() <= FIELDS:
        raise ValueError
    if row["approach"] not in APPROACHES:
        raise ValueError
    for key, value in row.items():
        if key != "approach" and (type(value) is not int or not 0 <= value <= 10**12):
            raise ValueError
    size = row["features"]
    if size < 1 or any(row.get(key, 0) > size for key in SHARES):
        raise ValueError
    if row["approach"] in ("A", "C") and size != 1:
        raise ValueError
    if row["approach"] in ("B", "D") and size < 2:
        raise ValueError
    if row["approach"] != "unknown" and "prior" in row:
        if row["prior"] != (size if row["approach"] in ("C", "D") else 0):
            raise ValueError


def band(value, limits, lower=0):
    for limit in limits:
        if value < limit:
            return f"[{lower},{limit})"
        lower = limit
    return f">={limits[-1]}"


def aggregate(lines):
    groups = defaultdict(list)
    for line in lines:
        row = json.loads(line, object_pairs_hook=unique_fields)
        validate(row)
        groups[row["approach"]].append(row)
    output = {}
    for approach, rows in groups.items():
        if len(rows) < MIN_CYCLES:
            continue
        features = sum(row["features"] for row in rows)
        result = {
            "cycles": band(len(rows), (10, 20, 50, 100), MIN_CYCLES),
            "features_per_cycle": band(features / len(rows), (2, 4, 8, 16)),
        }
        for key in SHARES + RATES + ("requested",):
            if not all(key in row for row in rows):
                continue
            total = sum(row[key] for row in rows)
            if key in SHARES:
                result[key + "_pct"] = band(100 * total / features, (25, 50, 75))
            elif key == "requested":
                result["requested_per_cycle"] = band(total / len(rows), (2, 4, 8, 16))
            else:
                limits = {
                    "tokens": (1000, 10000, 100000, 1000000),
                    "person_minutes": (30, 60, 120, 240, 480),
                    "charge_cents": (10, 100, 1000, 10000),
                }.get(key, (0.25, 0.5, 1, 2, 4))
                result[key + "_per_feature"] = band(total / features, limits)
        output[approach] = result
    return {"schema": 1, "groups": output}


if __name__ == "__main__":
    try:
        report = aggregate(sys.stdin)
    except (ValueError, RecursionError, OverflowError):
        sys.exit("Invalid coded metrics. Check the local schema. No export written.")
    print(json.dumps(report, sort_keys=True, indent=2))
