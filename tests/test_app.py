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