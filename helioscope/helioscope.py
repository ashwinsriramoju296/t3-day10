"""Helioscope: inverter-level solar generation analytics.

Source dataset: "Solar Power Generation Data" (Kaggle, anikannal), two solar
plants in India, 15 minute inverter-level readings. This module works on a
committed slice of that data (helioscope/data/sample.csv).
"""
import csv
import statistics
from collections import defaultdict


REQUIRED_COLUMNS = ["DATE_TIME", "PLANT_ID", "SOURCE_KEY", "DC_POWER",
                    "AC_POWER", "DAILY_YIELD", "TOTAL_YIELD"]


def load_generation(path):
    """Load inverter generation rows from a CSV file."""
    rows = []
    with open(path, newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [c for c in REQUIRED_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError("missing columns: " + ", ".join(missing))
        for raw in reader:
            rows.append({
                "date_time": raw["DATE_TIME"].strip(),
                "plant_id": raw["PLANT_ID"].strip(),
                "source_key": raw["SOURCE_KEY"].strip(),
                "dc_power": float(raw["DC_POWER"]),
                "ac_power": float(raw["AC_POWER"]),
                "daily_yield": float(raw["DAILY_YIELD"]),
                "total_yield": float(raw["TOTAL_YIELD"]),
            })
    return rows


def daily_yield_by_inverter(rows):
    """Return {date: {inverter: daily_yield}} using the last reading of each day."""
    best = {}
    for row in rows:
        date = row["date_time"].split()[0]
        key = (date, row["source_key"])
        if key not in best or row["daily_yield"] >= best[key]["daily_yield"]:
            best[key] = row
    result = defaultdict(dict)
    for (date, inverter), row in best.items():
        result[date][inverter] = row["daily_yield"]
    return {date: dict(invs) for date, invs in result.items()}


def fleet_daily_totals(daily):
    """Return {date: total fleet yield}."""
    return {date: round(sum(invs.values()), 2) for date, invs in daily.items()}


def detect_underperformers(daily, threshold=2.0):
    """Flag inverters whose mean daily yield is more than threshold std below fleet mean.

    Returns a list of (inverter, mean_yield, z_score) tuples, worst first.
    """
    by_inverter = defaultdict(list)
    for invs in daily.values():
        for inverter, yield_value in invs.items():
            by_inverter[inverter].append(yield_value)

    means = {inv: statistics.fmean(values) for inv, values in by_inverter.items()
             if values}
    if len(means) < 2:
        return []

    fleet_mean = statistics.fmean(means.values())
    fleet_sd = statistics.pstdev(means.values())
    if fleet_sd == 0:
        return []

    flagged = []
    for inverter, mean_value in means.items():
        z_score = (mean_value - fleet_mean) / fleet_sd
        if z_score < -threshold:
            flagged.append((inverter, round(mean_value, 2), round(z_score, 2)))
    flagged.sort(key=lambda item: item[2])
    return flagged


def conversion_efficiency(rows):
    """Return {inverter: mean AC/DC conversion ratio} for rows with positive DC power."""
    by_inverter = defaultdict(list)
    for row in rows:
        if row["dc_power"] > 0:
            by_inverter[row["source_key"]].append(row["ac_power"] / row["dc_power"])
    return {inv: round(statistics.fmean(values), 4)
            for inv, values in by_inverter.items() if values}


def forecast_next_day(daily_totals, window=7):
    """Forecast next day fleet yield using a simple moving average of recent days."""
    series = sorted(daily_totals.items())
    values = [value for _, value in series][-window:]
    if not values:
        return 0.0
    return round(statistics.fmean(values), 2)


def top_inverters(daily, limit=5):
    """Return the top inverters by mean daily yield, highest first."""
    by_inverter = defaultdict(list)
    for invs in daily.values():
        for inverter, yield_value in invs.items():
            by_inverter[inverter].append(yield_value)
    ranked = sorted(
        ((inv, statistics.fmean(vals)) for inv, vals in by_inverter.items() if vals),
        key=lambda item: item[1],
        reverse=True,
    )
    return [(inv, round(mean_value, 2)) for inv, mean_value in ranked[:limit]]