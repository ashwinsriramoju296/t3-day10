"""Desaliq: water chemistry analytics for the Carlsbad Desalination Plant.

Source dataset: "Water chemistry analysis of samples collected at the
Carlsbad Desalination Plant" (BCO-DMO, dataset 564132, Adina Paytan,
UC Santa Cruz), 248 samples, 2014-2016, surface and bottom water offshore
of the discharge channel. This module works on the committed slice
(desaliq/data/sample.csv).
"""
import csv
import statistics
from collections import defaultdict


def _to_float(value):
    if value is None:
        return None
    value = value.strip()
    if value in ("", "NA", "N/A", "null", "NaN"):
        return None
    return float(value)


def load_samples(path):
    """Load water chemistry samples from a CSV file."""
    rows = []
    with open(path, newline="") as handle:
        reader = csv.DictReader(handle)
        for raw in reader:
            rows.append({
                "year": raw["year"].strip(),
                "site": raw["Site"].strip(),
                "date": raw["date_Fieldtrip"].strip(),
                "location": raw["location_water_col"].strip(),
                "station": raw["Station"].strip(),
                "latitude": _to_float(raw["Latitude"]),
                "longitude": _to_float(raw["Longitude"]),
                "salinity": _to_float(raw["Salinity"]),
                "temp": _to_float(raw["Temp"]),
                "chl_a": _to_float(raw["Chl_A"]),
                "ph": _to_float(raw["pH"]),
                "doc": _to_float(raw["Dissolved_organic_carbon"]),
                "no3": _to_float(raw["NO3"]),
                "po4": _to_float(raw["PO4"]),
                "sio": _to_float(raw["SiO"]),
            })
    return rows


def site_summary(rows):
    """Return per-site summary statistics."""
    by_site = defaultdict(list)
    for row in rows:
        by_site[row["site"]].append(row)

    result = {}
    for site, samples in by_site.items():
        salinity = [s["salinity"] for s in samples if s["salinity"] is not None]
        temp = [s["temp"] for s in samples if s["temp"] is not None]
        ph = [s["ph"] for s in samples if s["ph"] is not None]
        result[site] = {
            "n": len(samples),
            "mean_salinity": round(statistics.fmean(salinity), 3) if salinity else None,
            "mean_temp": round(statistics.fmean(temp), 3) if temp else None,
            "mean_ph": round(statistics.fmean(ph), 3) if ph else None,
        }
    return result


def location_summary(rows):
    """Return per sampling location (Surface/Bottom) summary statistics."""
    by_location = defaultdict(list)
    for row in rows:
        by_location[row["location"]].append(row)

    result = {}
    for location, samples in by_location.items():
        salinity = [s["salinity"] for s in samples if s["salinity"] is not None]
        result[location] = {
            "n": len(samples),
            "mean_salinity": round(statistics.fmean(salinity), 3) if salinity else None,
        }
    return result


DEFAULT_THRESHOLDS = {
    "salinity": (None, 34.0),
    "ph": (7.5, None),
    "temp": (None, 22.0),
}


def flag_anomalies(rows, thresholds=None):
    """Flag samples that fall outside the given (min, max) thresholds.

    thresholds maps a column name to a (min, max) tuple where None means no bound.
    Returns a list of dicts with station, site, location and reasons.
    """
    thresholds = thresholds if thresholds is not None else DEFAULT_THRESHOLDS
    flagged = []
    for row in rows:
        reasons = []
        for field, (low, high) in thresholds.items():
            value = row.get(field)
            if value is None:
                continue
            if low is not None and value < low:
                reasons.append(field + "_low")
            if high is not None and value > high:
                reasons.append(field + "_high")
        if reasons:
            flagged.append({
                "station": row["station"],
                "site": row["site"],
                "location": row["location"],
                "reasons": reasons,
            })
    return flagged


def water_quality_index(row):
    """Compute a simple 0-100 water quality score for one sample."""
    score = 100.0
    if row["salinity"] is not None:
        score -= min(40.0, abs(row["salinity"] - 33.0) * 4.0)
    if row["ph"] is not None:
        score -= min(30.0, abs(row["ph"] - 8.0) * 15.0)
    if row["temp"] is not None:
        score -= min(30.0, abs(row["temp"] - 18.0) * 3.0)
    return round(max(0.0, score), 2)


def mean_quality_index(rows):
    """Return the mean water quality index across samples."""
    if not rows:
        return 0.0
    return round(statistics.fmean(water_quality_index(row) for row in rows), 2)