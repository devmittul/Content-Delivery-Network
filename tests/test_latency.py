import pytest

from cdn.latency import LatencySimulator


def test_cache_hit_latency():

    latency = LatencySimulator()

    result = latency.calculate_total_latency(
        10,
        50,
        True
    )

    assert result == 20


def test_cache_miss_latency():

    latency = LatencySimulator()

    result = latency.calculate_total_latency(
        10,
        50,
        False
    )

    assert result == 120


def test_simulate_delay():

    delays = []

    latency = LatencySimulator(
        sleeper=delays.append
    )

    latency.simulate_delay(100)

    assert delays == [0.1]


def test_zero_latency():

    latency = LatencySimulator()

    result = latency.calculate_total_latency(
        0,
        0,
        True
    )

    assert result == 0


def test_miss_latency_greater_than_hit():

    latency = LatencySimulator()

    hit = latency.calculate_total_latency(
        10,
        50,
        True
    )

    miss = latency.calculate_total_latency(
        10,
        50,
        False
    )

    assert miss > hit