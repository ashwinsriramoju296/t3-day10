import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from desaliq import (
    load_samples,
    site_summary,
    location_summary,
    flag_anomalies,
    water_quality_index,
    mean_quality_index,
)

SAMPLE = os.path.join(os.path.dirname(__file__), "..", "data", "sample.csv")


def test_load_samples():
    rows = load_samples(SAMPLE)
    assert len(rows) > 200
    assert "salinity" in rows[0]
    assert rows[0]["site"] in ("Intake", "Discharge", "Ref", "Control")


def test_site_summary():
    rows = load_samples(SAMPLE)
    summary = site_summary(rows)
    assert len(summary) > 0
    for site, stats in summary.items():
        assert stats["n"] > 0


def test_location_summary():
    rows = load_samples(SAMPLE)
    summary = location_summary(rows)
    assert len(summary) > 0


def test_flag_anomalies_returns_list():
    rows = load_samples(SAMPLE)
    flagged = flag_anomalies(rows)
    assert isinstance(flagged, list)


def test_water_quality_index_range():
    rows = load_samples(SAMPLE)
    for row in rows[:20]:
        score = water_quality_index(row)
        assert 0.0 <= score <= 100.0


def test_mean_quality_index():
    rows = load_samples(SAMPLE)
    value = mean_quality_index(rows)
    assert 0.0 <= value <= 100.0