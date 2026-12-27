from cdn.origin_server import OriginServer
from cdn.edge_server import EdgeServer
from cdn.geo_utils import LOCATIONS
from cdn.router import Router
from cdn.simulator import RequestSimulator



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
router.add_edge(
    "singapore",
    LOCATIONS["singapore"],
    singapore
)
router.add_edge("london", LOCATIONS["london"], london)


simulator = RequestSimulator(
    router,
    LOCATIONS["jaipur"]
)

user_location = LOCATIONS["jaipur"]





response1 = simulator.simulate_request(
    user_location,
    "video1"
)

print("Request 1:", response1)



response2 = simulator.simulate_request(
    user_location,
    "video1"
)

print("Request 2:", response2)



router.set_health("delhi", False)




response3 = simulator.simulate_request(
    user_location,
    "video1"
)

print("Request 3:", response3)



print("\nCDN Metrics:")

stats = simulator.metrics.get_stats()

for key, value in stats.items():
    print(f"{key}: {value}")