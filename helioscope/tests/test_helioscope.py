import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from helioscope import (
    load_generation,
    daily_yield_by_inverter,
    fleet_daily_totals,
    detect_underperformers,
    conversion_efficiency,
    forecast_next_day,
    top_inverters,
)

SAMPLE = os.path.join(os.path.dirname(__file__), "..", "data", "sample.csv")


def test_load_generation():
    rows = load_generation(SAMPLE)
    assert len(rows) > 100
    assert set(rows[0]) == {"date_time", "plant_id", "source_key", "dc_power",
                            "ac_power", "daily_yield", "total_yield"}


def test_daily_yield_by_inverter():
    rows = load_generation(SAMPLE)
    daily = daily_yield_by_inverter(rows)
    assert len(daily) >= 1
    for date, invs in daily.items():
        assert isinstance(invs, dict)
        assert len(invs) > 0


def test_fleet_daily_totals():
    rows = load_generation(SAMPLE)
    daily = daily_yield_by_inverter(rows)
    totals = fleet_daily_totals(daily)
    assert len(totals) == len(daily)
    for value in totals.values():
        assert value >= 0


def test_conversion_efficiency():
    rows = load_generation(SAMPLE)
    eff = conversion_efficiency(rows)
    assert len(eff) > 0
    for value in eff.values():
        assert 0.0 <= value <= 1.5


def test_detect_underperformers_returns_list():
    rows = load_generation(SAMPLE)
    daily = daily_yield_by_inverter(rows)
    result = detect_underperformers(daily)
    assert isinstance(result, list)


def test_forecast_next_day():
    assert forecast_next_day({"d1": 100.0, "d2": 200.0}) == 150.0
    assert forecast_next_day({}) == 0.0


def test_top_inverters():
    rows = load_generation(SAMPLE)
    daily = daily_yield_by_inverter(rows)
    top = top_inverters(daily, limit=3)
    assert len(top) <= 3
    if len(top) >= 2:
        assert top[0][1] >= top[1][1]