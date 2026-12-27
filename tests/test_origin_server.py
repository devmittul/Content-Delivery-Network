import pytest

from cdn.origin_server import OriginServer


@pytest.fixture
def origin_server():
    origin_server = OriginServer()
    origin_server.add_content("hello", "Hello, World!")
    return origin_server


def test_add_content(origin_server):
    origin_server.add_content("about", "Welcome to GeoCDN.")

    assert origin_server.get_content("about") == "Welcome to GeoCDN."


def test_get_content(origin_server):
    assert origin_server.get_content("hello") == "Hello, World!"


def test_update_content(origin_server):
    origin_server.update_content("hello", "Updated content")

    assert origin_server.get_content("hello") == "Updated content"


def test_delete_content(origin_server):
    origin_server.delete_content("hello")

    assert "hello" not in origin_server.list_content()


def test_list_content(origin_server):
    origin_server.add_content("about", "About GeoCDN")

    assert origin_server.list_content() == ["hello", "about"]


def test_duplicate_content(origin_server):
    with pytest.raises(ValueError):
        origin_server.add_content("hello", "Duplicate content")


def test_missing_content(origin_server):
    with pytest.raises(KeyError):
        origin_server.get_content("unknown")
