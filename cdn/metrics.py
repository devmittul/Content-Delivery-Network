class MetricsManager:

    def __init__(self):
        self.total_requests = 0

        self.cache_hits = 0
        self.cache_misses = 0

        self.origin_fetches = 0

        self.total_latency = 0

        self.edge_requests = {}

    def record_request(
        self,
        edge_name,
        cache_hit,
        latency
    ):

        self.total_requests += 1

        if cache_hit:
            self.cache_hits += 1
        else:
            self.cache_misses += 1

        self.total_latency += latency

        if edge_name not in self.edge_requests:
            self.edge_requests[edge_name] = 0

        self.edge_requests[edge_name] += 1

    def record_origin_fetch(self):

        self.origin_fetches += 1

    def get_hit_ratio(self):

        if self.total_requests == 0:
            return 0

        return (
            self.cache_hits / self.total_requests
        ) * 100

    def get_average_latency(self):

        if self.total_requests == 0:
            return 0

        return (
            self.total_latency / self.total_requests
        )

    def get_stats(self):

        return {
            "total_requests": self.total_requests,
            "cache_hits": self.cache_hits,
            "cache_misses": self.cache_misses,
            "origin_fetches": self.origin_fetches,
            "hit_ratio": self.get_hit_ratio(),
            "average_latency_ms": self.get_average_latency(),
            "edge_requests": self.edge_requests.copy()
        }

    def reset(self):

        self.total_requests = 0

        self.cache_hits = 0
        self.cache_misses = 0

        self.origin_fetches = 0

        self.total_latency = 0

        self.edge_requests.clear()