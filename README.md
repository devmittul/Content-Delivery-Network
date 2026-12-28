# GeoCDN

An interactive, geographically aware CDN simulator built with Python and Flask. GeoCDN demonstrates nearest-edge routing, origin fetches, edge caching, cache expiration, LRU eviction, latency simulation, failover behavior, and request metrics through a browser dashboard and REST API.

![GeoCDN dashboard](https://img.shields.io/badge/GeoCDN-CDN%20Simulator-0d6efd)

## Features

- **Geographic routing:** Uses the Haversine formula to select the healthy edge server nearest to a user.
- **Edge caching:** Each edge has an independent LRU cache with capacity and TTL limits.
- **Origin server:** Stores the available demo content and supplies cache misses.
- **Automatic failover:** Routes to the next nearest healthy edge when an edge becomes unavailable.
- **Health controls:** Take individual edge servers online or offline from the dashboard.
- **Latency simulation:** Estimates request latency using user-to-edge and edge-to-origin distances.
- **Live metrics:** Shows total requests, cache hits, cache misses, hit ratio, origin fetches, and edge usage.
- **Request history:** Displays recent requests, selected edges, cache status, and response details.
- **Reset action:** Clears every cache and resets metrics and dashboard history.

## Demo Content

The simulator starts with two content items:

| Content ID | Response value |
|---|---|
| `video1` | `Video Data` |
| `image1` | `Image Data` |

Supported request locations are Jaipur, Delhi, Mumbai, Bengaluru, Singapore, London, Dubai, and New York.

## Architecture

```text
Browser Dashboard
       |
       v
Flask API (app.py)
       |
       v
Request Simulator
       |
       v
Nearest-Healthy-Edge Router
       |
       +----> Delhi Edge ----+
       +----> Mumbai Edge ---+
       +----> Singapore Edge > Edge Cache (LRU + TTL)
       +----> London Edge ---+
                             |
                             v
                       Origin Server
```

### Component Overview

| Component | Responsibility |
|---|---|
| `app.py` | Flask application, dashboard route, and REST API |
| `cdn/geo_utils.py` | Geographic coordinates and Haversine distance calculations |
| `cdn/router.py` | Nearest-edge selection and edge failover |
| `cdn/edge_server.py` | Edge-level content retrieval and cache integration |
| `cdn/cache_manager.py` | LRU eviction, TTL expiration, invalidation, and clearing |
| `cdn/origin_server.py` | In-memory content storage |
| `cdn/latency.py` | Simulated network delay |
| `cdn/metrics.py` | Request and cache metrics |
| `cdn/simulator.py` | End-to-end request execution and metric recording |
| `templates/index.html` | Dashboard markup |
| `static/js/dashboard.js` | API calls and dynamic dashboard updates |
| `static/CSS/style.css` | Dashboard styling |
| `tests/` | Unit and API test suite |

## How It Works

1. A user chooses a location and content item in the dashboard.
2. The router calculates the distance from the user to every healthy edge server.
3. The nearest healthy edge receives the request.
4. The edge checks its cache:
   - A valid cache entry is a **cache hit**.
   - A missing or expired entry is a **cache miss**.
5. On a miss, the edge fetches content from the origin and stores it in the cache.
6. The simulator calculates latency, records metrics, and returns the response.
7. If an edge fails or is taken offline, the router selects the next nearest healthy edge.

The cache capacity is **3 entries per edge** and the TTL is **60 seconds**. Eviction follows least-recently-used behavior.

## Requirements

- Python 3.10 or newer
- Flask
- pytest

## Installation

Clone the repository and enter the project directory:

```bash
git clone <your-repository-url>
cd Content-Delivery-Network
```

Create and activate a virtual environment.

Linux/macOS:

```bash
python3 -m venv env
source env/bin/activate
```

Windows PowerShell:

```powershell
python -m venv env
.\env\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Running the Application

Start the Flask development server:

```bash
python app.py
```

Open <http://127.0.0.1:5000> in a browser.

The server also supports Flask CLI execution:

```bash
flask --app app run --debug
```

## Dashboard Usage

1. Select a user location.
2. Choose `Video 1` or `Image 1`.
3. Send the request.
4. Compare cache status, selected edge, latency, and response time.
5. Click an edge status button to take it offline or restore it.
6. Use **Reset All Data** to clear caches, metrics, and request history.

Changing an edge's health or resetting the application is temporary and is stored only in memory.

## REST API

### Simulate a request

```http
POST /api/request
Content-Type: application/json
```

```json
{
  "location": "jaipur",
  "content_id": "video1"
}
```

Successful response:

```json
{
  "edge": "delhi",
  "content": "Video Data",
  "cache_hit": false,
  "simulated_latency_ms": 4.706,
  "response_time_ms": 7.83,
  "user_location": "jaipur"
}
```

Example with `curl`:

```bash
curl -X POST http://127.0.0.1:5000/api/request \
  -H "Content-Type: application/json" \
  -d '{"location":"jaipur","content_id":"video1"}'
```

### Get edge health

```http
GET /api/edges
```

### Get edge distances

```http
GET /api/edge-distances?location=jaipur
```

This response includes the selected edge and each edge's distance from the user and origin.

### Update edge health

```http
PATCH /api/edges/delhi
Content-Type: application/json
```

```json
{
  "healthy": false
}
```

### Get metrics

```http
GET /api/metrics
```

Example metrics:

```json
{
  "total_requests": 2,
  "cache_hits": 1,
  "cache_misses": 1,
  "origin_fetches": 1,
  "hit_ratio": 50.0,
  "average_latency_ms": 3.2,
  "edge_requests": {
    "delhi": 2
  }
}
```

### Reset the simulator

```http
POST /api/reset
```

## API Error Responses

| Status | Meaning |
|---|---|
| `400` | Missing or invalid JSON, location, content ID, or health value |
| `404` | Unknown edge or unknown content |
| `503` | No healthy edge servers available |

## Testing

Run the complete test suite:

```bash
python -m pytest
```

Run tests with verbose output:

```bash
python -m pytest -v
```

Run a specific test module:

```bash
python -m pytest tests/test_app.py
```

The suite covers routing, cache behavior, failover, geographic calculations, latency, metrics, origin data, edge servers, simulation, and Flask endpoints.

## Project Structure

```text
Content-Delivery-Network/
├── app.py
├── cdn/
│   ├── cache_manager.py
│   ├── edge_server.py
│   ├── geo_utils.py
│   ├── latency.py
│   ├── metrics.py
│   ├── origin_server.py
│   ├── router.py
│   └── simulator.py
├── static/
│   ├── CSS/style.css
│   └── js/dashboard.js
├── templates/
│   └── index.html
├── tests/
├── requirements.txt
└── README.md
```

## Limitations

This project is an educational simulator, not a production CDN. It uses:

- In-memory state that resets when the process stops
- Demo string content instead of files or objects
- Simulated rather than measured network latency
- A single Flask process without distributed coordination
- No authentication, TLS, persistence, rate limiting, or replication

## Contributing

Contributions are welcome. Before submitting a change:

1. Create a focused branch.
2. Follow the existing module structure and Python style.
3. Add or update tests for behavior changes.
4. Run the complete test suite.
5. Open a pull request describing the change.

## License

No license has been added to this repository yet. Add an appropriate `LICENSE` file before distributing or using the project beyond private/educational purposes.
