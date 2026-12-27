import pytest

from cdn.metrics import MetricsManager


@pytest.fixture
def metrics():
    return MetricsManager()


def test_initial_metrics(metrics):

    assert metrics.total_requests == 0
    assert metrics.cache_hits == 0
    assert metrics.cache_misses == 0
    assert metrics.origin_fetches == 0
    assert metrics.total_latency == 0
    assert metrics.edge_requests == {}


def test_record_cache_hit(metrics):

    metrics.record_request(
        "delhi",
        True,
        20
    )

    assert metrics.total_requests == 1
    assert metrics.cache_hits == 1
    assert metrics.cache_misses == 0


def test_record_cache_miss(metrics):

    metrics.record_request(
        "delhi",
        False,
        100
    )

    assert metrics.total_requests == 1
    assert metrics.cache_hits == 0
    assert metrics.cache_misses == 1


def test_origin_fetch(metrics):

    metrics.record_origin_fetch()

    assert metrics.origin_fetches == 1


def test_hit_ratio(metrics):

    metrics.record_request("delhi", True, 20)
    metrics.record_request("delhi", True, 20)
    metrics.record_request("delhi", False, 100)

    assert metrics.get_hit_ratio() == pytest.approx(
        66.67,
        abs=0.01
    )


def test_average_latency(metrics):

    metrics.record_request("delhi", True, 20)
    metrics.record_request("delhi", False, 100)

    assert metrics.get_average_latency() == 60


def test_edge_requests(metrics):

    metrics.record_request("delhi", True, 20)
    metrics.record_request("delhi", False, 100)
    metrics.record_request("mumbai", True, 30)

    assert metrics.edge_requests == {
        "delhi": 2,
        "mumbai": 1
    }


def test_zero_requests(metrics):

    assert metrics.get_hit_ratio() == 0
    assert metrics.get_average_latency() == 0


def test_get_stats(metrics):

    metrics.record_request("delhi", True, 20)

    stats = metrics.get_stats()

    assert stats["total_requests"] == 1
    assert stats["cache_hits"] == 1
    assert stats["hit_ratio"] == 100
    assert stats["average_latency_ms"] == 20
    assert stats["edge_requests"] == {
        "delhi": 1
    }


def test_reset(metrics):

    metrics.record_request("delhi", True, 20)
    metrics.record_origin_fetch()

    metrics.reset()

    assert metrics.total_requests == 0
    assert metrics.cache_hits == 0
    assert metrics.cache_misses == 0
    assert metrics.origin_fetches == 0
    assert metrics.total_latency == 0
    assert metrics.edge_requests == {}


def test_stats_dictionary_is_independent(metrics):

    metrics.record_request("delhi", True, 20)

    stats = metrics.get_stats()

    stats["edge_requests"]["delhi"] = 100

    assert metrics.edge_requests["delhi"] == 1