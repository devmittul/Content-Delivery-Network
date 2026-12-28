import pytest

import app as app_module
from cdn.geo_utils import LOCATIONS


@pytest.mark.parametrize(
    "location",
    [
        "jaipur",
        "delhi",
        "mumbai",
        "bengaluru",
        "singapore",
        "london",
        "dubai",
        "new_york",
    ]
)
def test_request_includes_location_and_selected_edge(
    location,
    monkeypatch
):
    monkeypatch.setattr(
        app_module.simulator,
        "simulate_request",
        lambda user_location, content_id: {
            "edge": "delhi",
            "content": "Video Data",
            "cache_hit": False,
            "simulated_latency_ms": 100,
            "response_time_ms": 101
        }
    )

    response = app_module.app.test_client().post(
        "/api/request",
        json={"location": location, "content_id": "video1"}
    )

    assert response.status_code == 200
    assert response.json["user_location"] == location
    assert response.json["edge"] == "delhi"


def test_edge_distances_include_all_edges_and_nearest_healthy_edge():
    response = app_module.app.test_client().get(
        "/api/edge-distances?location=jaipur"
    )

    assert response.status_code == 200
    assert response.json["selected_edge"] == "delhi"
    distances = {
        edge["name"]: edge
        for edge in response.json["edges"]
    }
    assert set(distances) == {"delhi", "mumbai", "singapore", "london"}
    assert distances["delhi"]["request_distance_km"] == pytest.approx(
        235.29, abs=0.01
    )
    assert distances["delhi"]["origin_distance_km"] == pytest.approx(
        235.29, abs=0.01
    )
    assert all(edge["healthy"] for edge in distances.values())


def test_edge_distances_select_nearest_healthy_edge(monkeypatch):
    monkeypatch.setitem(app_module.router.health, "delhi", False)

    response = app_module.app.test_client().get(
        "/api/edge-distances?location=jaipur"
    )

    assert response.status_code == 200
    assert response.json["selected_edge"] == "mumbai"


def test_edge_distances_reject_invalid_location():
    response = app_module.app.test_client().get(
        "/api/edge-distances?location=unknown"
    )

    assert response.status_code == 400
    assert response.json["error"] == "Invalid location"