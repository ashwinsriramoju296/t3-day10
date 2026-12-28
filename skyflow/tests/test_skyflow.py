import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from skyflow import (
    load_flights,
    on_time_rate,
    cancellation_rate,
    carrier_performance,
    delay_by_hour,
    top_routes,
    mean_distance,
)

SAMPLE = os.path.join(os.path.dirname(__file__), "..", "data", "sample.csv")


def test_load_flights():
    rows = load_flights(SAMPLE)
    assert len(rows) > 100
    assert "carrier" in rows[0]
    assert "arr_delay" in rows[0]


def test_on_time_rate_range():
    rows = load_flights(SAMPLE)
    rate = on_time_rate(rows)
    assert 0.0 <= rate <= 100.0


def test_cancellation_rate_range():
    rows = load_flights(SAMPLE)
    rate = cancellation_rate(rows)
    assert 0.0 <= rate <= 100.0


def test_carrier_performance():
    rows = load_flights(SAMPLE)
    perf = carrier_performance(rows)
    assert len(perf) > 0
    for carrier, stats in perf.items():
        assert stats["flights"] > 0
        assert 0.0 <= stats["on_time_rate"] <= 100.0


def test_delay_by_hour():
    rows = load_flights(SAMPLE)
    result = delay_by_hour(rows)
    assert isinstance(result, dict)


def test_top_routes():
    rows = load_flights(SAMPLE)
    routes = top_routes(rows, limit=3)
    assert len(routes) <= 3


def test_mean_distance():
    rows = load_flights(SAMPLE)
    value = mean_distance(rows)
    assert value > 0