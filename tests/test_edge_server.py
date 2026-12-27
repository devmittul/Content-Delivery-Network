import pytest

from cdn.edge_server import EdgeServer


class DummyOrigin:

    def __init__(self):
        self.calls = 0

        self.data = {
            "video1": "Video Data"
        }

    def get_content(self, content_id):

        self.calls += 1

        return self.data[content_id]


def test_edge_cache_hit():

    origin = DummyOrigin()

    edge = EdgeServer("Delhi", origin)

    edge.get_content("video1")
    edge.get_content("video1")
    edge.get_content("video1")

    assert origin.calls == 1


def test_independent_edge_caches():

    origin = DummyOrigin()

    delhi = EdgeServer("Delhi", origin)
    mumbai = EdgeServer("Mumbai", origin)

    delhi.get_content("video1")

    assert origin.calls == 1

    mumbai.get_content("video1")

    assert origin.calls == 2

    delhi.get_content("video1")
    mumbai.get_content("video1")

    assert origin.calls == 2


def test_edge_cache_invalidation():

    origin = DummyOrigin()

    edge = EdgeServer("Delhi", origin)

    edge.get_content("video1")

    edge.invalidate_cache("video1")

    edge.get_content("video1")

    assert origin.calls == 2


def test_clear_edge_cache():

    origin = DummyOrigin()

    edge = EdgeServer("Delhi", origin)

    edge.get_content("video1")

    edge.clear_cache()

    edge.get_content("video1")

    assert origin.calls == 2


def test_content_not_found():

    origin = DummyOrigin()

    edge = EdgeServer("Delhi", origin)

    with pytest.raises(KeyError):
        edge.get_content("unknown")