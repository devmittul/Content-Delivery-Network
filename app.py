
from cdn.origin_server import OriginServer
from cdn.edge_server import EdgeServer
from cdn.router import Router
from cdn.simulator import RequestSimulator
from cdn.geo_utils import LOCATIONS, calculate_distance
from flask import Flask, request, jsonify, render_template


app = Flask(__name__)




origin = OriginServer()

origin.add_content("video1", "Video Data")
origin.add_content("image1", "Image Data")



delhi = EdgeServer("delhi", origin)
mumbai = EdgeServer("mumbai", origin)
singapore = EdgeServer("singapore", origin)
london = EdgeServer("london", origin)




router = Router()

router.add_edge("delhi", LOCATIONS["delhi"], delhi)
router.add_edge("mumbai", LOCATIONS["mumbai"], mumbai)
router.add_edge("singapore", LOCATIONS["singapore"], singapore)
router.add_edge("london", LOCATIONS["london"], london)





simulator = RequestSimulator(
    router,
    LOCATIONS["jaipur"]
)


@app.route("/")
def home():
    return render_template("index.html")



@app.route("/api/request", methods=["POST"])
def simulate_request():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON body"}), 400

    location = data.get("location")
    content_id = data.get("content_id")

    if location not in LOCATIONS:
        return jsonify({"error": "Invalid location"}), 400

    if not isinstance(content_id, str) or not content_id:
        return jsonify({"error": "Content ID is required"}), 400

    try:
        result = simulator.simulate_request(
            LOCATIONS[location],
            content_id
        )
        result["user_location"] = location

        return jsonify(result)

    except KeyError:
        return jsonify({"error": "Content not found"}), 404

    except RuntimeError:
        return jsonify({"error": "No healthy edge servers"}), 503


@app.route("/api/edges", methods=["GET"])
def get_edges():
    return jsonify(router.health)


@app.route("/api/edge-distances", methods=["GET"])
def get_edge_distances():
    location = request.args.get("location")

    if location not in LOCATIONS:
        return jsonify({"error": "Invalid location"}), 400

    user_location = LOCATIONS[location]
    selected_edge = router.route(user_location)

    return jsonify({
        "selected_edge": selected_edge.name if selected_edge else None,
        "edges": [
            {
                "name": name,
                "healthy": router.health[name],
                "request_distance_km": round(
                    calculate_distance(user_location, edge_location),
                    2
                ),
                "origin_distance_km": round(
                    calculate_distance(
                        edge_location,
                        simulator.origin_location
                    ),
                    2
                )
            }
            for name, edge_location in router.locations.items()
        ]
    })


@app.route("/api/edges/<edge_name>", methods=["PATCH"])
def update_edge_health(edge_name):
    data = request.get_json(silent=True)

    if edge_name not in router.health:
        return jsonify({"error": "Edge not found"}), 404

    if not isinstance(data, dict) or not isinstance(
        data.get("healthy"), bool
    ):
        return jsonify({"error": "Healthy must be true or false"}), 400

    router.set_health(edge_name, data["healthy"])

    return jsonify({
        "edge": edge_name,
        "healthy": data["healthy"]
    })


@app.route("/api/metrics", methods=["GET"])
def get_metrics():
    return jsonify(simulator.metrics.get_stats())







@app.route("/api/reset", methods=["POST"])
def reset_all():

    for edge_name, edge in router.edges.items():

        edge.clear_cache()

        router.set_health(edge_name, True)

    simulator.metrics.reset()

    return jsonify({
        "message": "CDN reset successfully"
    })




if __name__ == "__main__":
    app.run(debug=True)
