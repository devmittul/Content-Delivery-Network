import pytest

from cdn.edge_server import EdgeServer
from cdn.geo_utils import LOCATIONS
from cdn.latency import LatencySimulator
from cdn.router import Router
from cdn.simulator import RequestSimulator


class DummyOrigin:

    def __init__(self):
        self.calls = 0

    def get_content(self, content_id):
        self.calls += 1

        return "Video Data"


@pytest.fixture
def setup_simulator():

    origin = DummyOrigin()

    router = Router()

    for name in [
        "delhi",
        "mumbai",
        "singapore",
        "london"
    ]:

        edge = EdgeServer(
            name,
            origin
        )

        router.add_edge(
            name,
            LOCATIONS[name],
            edge
        )

    delays = []

    latency = LatencySimulator(
        sleeper=delays.append
    )

    simulator = RequestSimulator(
        router,
        LOCATIONS["jaipur"],
        latency
    )

    return simulator, origin, delays


def test_cache_miss(setup_simulator):

    simulator, origin, delays = setup_simulator

    result = simulator.simulate_request(
        LOCATIONS["jaipur"],
        "video1"
    )

    assert result["cache_hit"] is False
    assert origin.calls == 1


def test_cache_hit(setup_simulator):

    simulator, origin, delays = setup_simulator

    simulator.simulate_request(
        LOCATIONS["jaipur"],
        "video1"
    )

    result = simulator.simulate_request(
        LOCATIONS["jaipur"],
        "video1"
    )

    assert result["cache_hit"] is True
    assert origin.calls == 1


def test_nearest_edge(setup_simulator):

    simulator, origin, delays = setup_simulator

    result = simulator.simulate_request(
        LOCATIONS["jaipur"],
        "video1"
    )

    assert result["edge"] == "delhi"


def test_london_user(setup_simulator):

    simulator, origin, delays = setup_simulator

    result = simulator.simulate_request(
        LOCATIONS["london"],
        "video1"
    )

    assert result["edge"] == "london"


def test_simulated_delay(setup_simulator):

    simulator, origin, delays = setup_simulator

    result = simulator.simulate_request(
        LOCATIONS["jaipur"],
        "video1"
    )

    expected_delay = (
        result["simulated_latency_ms"] / 1000
    )

    assert delays[0] == pytest.approx(
        expected_delay
    )


def test_hit_faster_than_miss(setup_simulator):

    simulator, origin, delays = setup_simulator

    miss = simulator.simulate_request(
        LOCATIONS["jaipur"],
        "video1"
    )

    hit = simulator.simulate_request(
        LOCATIONS["jaipur"],
        "video1"
    )

    assert hit["simulated_latency_ms"] < (
        miss["simulated_latency_ms"]
    )



def test_simulator_records_cache_miss(
    setup_simulator
):

    simulator, origin, delays = setup_simulator

    simulator.simulate_request(
        LOCATIONS["jaipur"],
        "video1"
    )

    metrics = simulator.metrics

    assert metrics.total_requests == 1
    assert metrics.cache_misses == 1
    assert metrics.cache_hits == 0
    assert metrics.origin_fetches == 1
    assert metrics.edge_requests == {
        "delhi": 1
    }


def test_simulator_records_cache_hit(
    setup_simulator
):

    simulator, origin, delays = setup_simulator

    simulator.simulate_request(
        LOCATIONS["jaipur"],
        "video1"
    )

    simulator.simulate_request(
        LOCATIONS["jaipur"],
        "video1"
    )

    metrics = simulator.metrics

    assert metrics.total_requests == 2
    assert metrics.cache_hits == 1
    assert metrics.cache_misses == 1
    assert metrics.origin_fetches == 1
    assert metrics.get_hit_ratio() == 50


def test_simulator_records_latency(
    setup_simulator
):

    simulator, origin, delays = setup_simulator

    response = simulator.simulate_request(
        LOCATIONS["jaipur"],
        "video1"
    )

    assert simulator.metrics.total_latency == (
        response["simulated_latency_ms"]
    )