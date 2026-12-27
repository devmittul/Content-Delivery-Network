from cdn.cache_manager import CacheManager


def test_cache_hit_and_miss():

    cache = CacheManager()

    cache.set("video1", "Video Data")

    assert cache.get("video1") == "Video Data"
    assert cache.get("video2") is None


def test_lru_eviction():

    cache = CacheManager(capacity=3)

    cache.set("A", "Data A")
    cache.set("B", "Data B")
    cache.set("C", "Data C")

    cache.get("A")

    cache.set("D", "Data D")

    assert cache.get("B") is None
    assert cache.get("A") == "Data A"
    assert cache.get("C") == "Data C"
    assert cache.get("D") == "Data D"


def test_cache_expiry():

    current_time = [0]

    cache = CacheManager(
        ttl=60,
        clock=lambda: current_time[0]
    )

    cache.set("A", "Data A")

    current_time[0] = 59

    assert cache.get("A") == "Data A"

    current_time[0] = 60

    assert cache.get("A") is None


def test_cache_invalidation():

    cache = CacheManager()

    cache.set("A", "Data A")
    cache.set("B", "Data B")

    cache.invalidate("A")

    assert cache.get("A") is None
    assert cache.get("B") == "Data B"


def test_clear_cache():

    cache = CacheManager()

    cache.set("A", "Data A")
    cache.set("B", "Data B")
    cache.set("C", "Data C")

    cache.clear()

    assert cache.get("A") is None
    assert cache.get("B") is None
    assert cache.get("C") is None