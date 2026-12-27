from time import perf_counter

from cdn.geo_utils import calculate_distance
from cdn.latency import LatencySimulator
from cdn.metrics import MetricsManager


class RequestSimulator:

    def __init__(
        self,
        router,
        origin_location,
        latency=None,
        metrics=None
    ):

        self.router = router
        self.origin_location = origin_location

        self.latency = (
            latency
            if latency is not None
            else LatencySimulator()
        )

        self.metrics = (
            metrics
            if metrics is not None
            else MetricsManager()
        )

    def get_network_latency(
        self,
        location1,
        location2
    ):

        distance = calculate_distance(
            location1,
            location2
        )

        return distance / 200

    def simulate_request(
        self,
        user_location,
        content_id
    ):

        start_time = perf_counter()

        edge, content, cache_hit = (
            self.router.get_content_with_details(
                user_location,
                content_id
            )
        )

        edge_location = self.router.locations[
            edge.name
        ]

        user_edge_latency = (
            self.get_network_latency(
                user_location,
                edge_location
            )
        )

        edge_origin_latency = (
            self.get_network_latency(
                edge_location,
                self.origin_location
            )
        )

        total_latency = (
            self.latency.calculate_total_latency(
                user_edge_latency,
                edge_origin_latency,
                cache_hit
            )
        )

        self.latency.simulate_delay(total_latency)

        end_time = perf_counter()

        self.metrics.record_request(
            edge.name,
            cache_hit,
            total_latency
        )

        if not cache_hit:
            self.metrics.record_origin_fetch()

        return {
            "edge": edge.name,
            "content": content,
            "cache_hit": cache_hit,
            "simulated_latency_ms": total_latency,
            "response_time_ms": (
                end_time - start_time
            ) * 1000
        }