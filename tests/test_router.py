import pytest

from cdn.router import Router
from cdn.geo_utils import LOCATIONS


class DummyEdge:

    def __init__(self, name):
        self.name = name
        self.calls = 0
        self.available = True

    def get_content(self, content_id):
        self.calls += 1

        if not self.available:
            raise ConnectionError("Edge unavailable")

        return f"{self.name}: {content_id}"

    def get_content_with_status(self, content_id):
        return self.get_content(content_id), False



@pytest.fixture
def setup_router():

    router = Router()

    delhi = DummyEdge("delhi")
    mumbai = DummyEdge("mumbai")
    singapore = DummyEdge("singapore")
    london = DummyEdge("london")

    router.add_edge("delhi", LOCATIONS["delhi"], delhi)
    router.add_edge("mumbai", LOCATIONS["mumbai"], mumbai)
    router.add_edge(
        "singapore",
        LOCATIONS["singapore"],
        singapore
    )
    router.add_edge("london", LOCATIONS["london"], london)

    return router, delhi, mumbai, singapore, london


def test_select_nearest_edge(setup_router):

    router, delhi, mumbai, singapore, london = setup_router

    selected = router.route(LOCATIONS["jaipur"])

    assert selected == delhi


def test_skip_unhealthy_edge(setup_router):

    router, delhi, mumbai, singapore, london = setup_router

    router.set_health("delhi", False)

    selected = router.route(LOCATIONS["jaipur"])

    assert selected == mumbai


def test_restore_edge_health(setup_router):

    router, delhi, mumbai, singapore, london = setup_router

    router.set_health("delhi", False)

    assert router.route(LOCATIONS["jaipur"]) == mumbai

    router.set_health("delhi", True)

    assert router.route(LOCATIONS["jaipur"]) == delhi


def test_automatic_failover(setup_router):

    router, delhi, mumbai, singapore, london = setup_router

    delhi.available = False

    result = router.get_content(
        LOCATIONS["jaipur"],
        "video1"
    )

    assert result == "mumbai: video1"
    assert router.health["delhi"] is False
    assert delhi.calls == 1
    assert mumbai.calls == 1


def test_multiple_edge_failures(setup_router):

    router, delhi, mumbai, singapore, london = setup_router

    delhi.available = False
    mumbai.available = False

    result = router.get_content(
        LOCATIONS["jaipur"],
        "video1"
    )

    assert result == "singapore: video1"


def test_all_edges_unhealthy(setup_router):

    router, delhi, mumbai, singapore, london = setup_router

    for name in router.edges:
        router.set_health(name, False)

    assert router.route(LOCATIONS["jaipur"]) is None

    with pytest.raises(RuntimeError):
        router.get_content(LOCATIONS["jaipur"], "video1")


def test_user_near_london(setup_router):

    router, delhi, mumbai, singapore, london = setup_router

    selected = router.route(LOCATIONS["london"])

    assert selected == london