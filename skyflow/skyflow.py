"""Skyflow: flight delay and on-time performance analytics.

Source dataset: "Flight Delay Dataset 2024" (Kaggle, hrishitpatil), 10,000
row sample of US domestic flights from the BTS On-Time Performance data.
This module works on the committed slice (skyflow/data/sample.csv).
"""
import csv
import statistics
from collections import defaultdict, Counter


def _to_float(value):
    if value is None:
        return None
    value = value.strip()
    if value in ("", "NA", "N/A", "null"):
        return None
    return float(value)


def load_flights(path):
    """Load flight rows from a CSV file."""
    rows = []
    with open(path, newline="") as handle:
        reader = csv.DictReader(handle)
        for raw in reader:
            crs = (raw.get("crs_dep_time") or "").strip()
            rows.append({
                "fl_date": (raw.get("fl_date") or "").strip(),
                "carrier": (raw.get("op_unique_carrier") or "").strip(),
                "origin": (raw.get("origin") or "").strip(),
                "dest": (raw.get("dest") or "").strip(),
                "dep_delay": _to_float(raw.get("dep_delay")),
                "arr_delay": _to_float(raw.get("arr_delay")),
                "cancelled": (raw.get("cancelled") or "").strip() == "1",
                "distance": _to_float(raw.get("distance")),
                "crs_dep_time": crs,
            })
    return rows


def _dep_hour(row):
    crs = row["crs_dep_time"]
    if len(crs) <= 2:
        return "00"
    return crs[:-2].zfill(2)


def on_time_rate(rows, delay_threshold=15.0):
    """Percentage of flights arriving within delay_threshold minutes (not cancelled)."""
    if not rows:
        return 0.0
    on_time = sum(1 for row in rows
                  if not row["cancelled"]
                  and (row["arr_delay"] or 0.0) <= delay_threshold)
    return round(on_time / len(rows) * 100.0, 2)


def cancellation_rate(rows):
    """Percentage of cancelled flights."""
    if not rows:
        return 0.0
    cancelled = sum(1 for row in rows if row["cancelled"])
    return round(cancelled / len(rows) * 100.0, 2)


def carrier_performance(rows):
    """Return {carrier: {flights, on_time_rate, avg_arr_delay, cancellations}}."""
    by_carrier = defaultdict(list)
    for row in rows:
        by_carrier[row["carrier"]].append(row)

    result = {}
    for carrier, flights in by_carrier.items():
        delays = [f["arr_delay"] for f in flights if f["arr_delay"] is not None]
        result[carrier] = {
            "flights": len(flights),
            "on_time_rate": on_time_rate(flights),
            "avg_arr_delay": round(statistics.fmean(delays), 2) if delays else 0.0,
            "cancellations": sum(1 for f in flights if f["cancelled"]),
        }
    return result


def delay_by_hour(rows):
    """Return {departure_hour: mean arrival delay}."""
    by_hour = defaultdict(list)
    for row in rows:
        if row["arr_delay"] is not None:
            by_hour[_dep_hour(row)].append(row["arr_delay"])
    return {hour: round(statistics.fmean(values), 2)
            for hour, values in sorted(by_hour.items()) if values}


def top_routes(rows, limit=5):
    """Return the busiest routes as (origin, dest, flights, delayed)."""
    counts = Counter()
    delayed = Counter()
    for row in rows:
        key = (row["origin"], row["dest"])
        counts[key] += 1
        if (row["arr_delay"] or 0.0) > 15.0:
            delayed[key] += 1
    ranked = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    return [(origin, dest, count, delayed[(origin, dest)])
            for (origin, dest), count in ranked[:limit]]


def mean_distance(rows):
    """Return the mean flight distance."""
    values = [row["distance"] for row in rows if row["distance"] is not None]
    if not values:
        return 0.0
    return round(statistics.fmean(values), 2)