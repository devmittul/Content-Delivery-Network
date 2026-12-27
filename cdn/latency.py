from time import sleep


class LatencySimulator:

    def __init__(self, sleeper=sleep):
        self.sleeper = sleeper


    def simulate_delay(self, latency_ms):
        self.sleeper(latency_ms / 1000)


    def calculate_total_latency(
        self,
        user_edge_latency,
        edge_origin_latency,
        cache_hit
    ):
        

        total = 2 * user_edge_latency

        if not cache_hit:
            total += 2 * edge_origin_latency

        return total