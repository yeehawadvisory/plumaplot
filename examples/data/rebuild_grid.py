"""Rebuild the ERCO-only extract from the two EIA-930 files described in SOURCES.md.
Run with Python 3.9+ and a time zone database. No network calls or API keys.
"""

import csv
import hashlib
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo


def read_erco(directory):
    local = ZoneInfo("America/Chicago")
    observations = {}
    for half in ("Jan_Jun", "Jul_Dec"):
        file = Path(directory) / f"EIA930_BALANCE_2024_{half}.csv"
        with file.open(encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                if r["Balancing Authority"] != "ERCO":
                    continue
                utc_end = datetime.strptime(
                    r["UTC Time at End of Hour"], "%m/%d/%Y %I:%M:%S %p"
                ).replace(tzinfo=timezone.utc)
                start = utc_end - timedelta(hours=1)
                if start in observations or not r["Demand (MW)"]:
                    raise ValueError(f"Missing or duplicate reading at {start}")
                observations[start] = int(r["Demand (MW)"])
    ordered = sorted(observations)
    first = datetime(2024, 1, 1, tzinfo=local).astimezone(timezone.utc)
    if ordered != [first + timedelta(hours=h) for h in range(8784)]:
        raise ValueError("Expected 8,784 consecutive hours in local 2024")
    digest = hashlib.sha256(
        "".join(str(observations[t]) + "\n" for t in ordered).encode()
    ).hexdigest()
    if digest != "543b02f7486f3e6a44171eba012b74a4495bce2fe1e82e2a96b5d8dca07678fd":
        raise ValueError(
            "This EIA extract has changed since the example. Review revisions before comparing."
        )
    buckets = defaultdict(list)
    for t in ordered:
        when = t.astimezone(local)
        buckets[when.month, when.hour].append(observations[t])
    print(
        "Peak hour starting",
        max(observations, key=observations.get).astimezone(local),
        max(observations.values()),
        "MW",
    )
    return [(m, h, len(v), sum(v)) for (m, h), v in sorted(buckets.items())]


if __name__ == "__main__":
    rows = read_erco(sys.argv[1])
    with Path(sys.argv[2]).open("x", newline="", encoding="utf-8") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(("month", "hour_start_ct", "observations", "sum_mw"))
        w.writerows(rows)
    print(
        len(rows), "bins", sum(r[2] for r in rows), "hours", sum(r[3] for r in rows), "MWh"
    )
