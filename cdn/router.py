from cdn.geo_utils import calculate_distance



class Router:

    def __init__(self):
        self.edges = {}
        self.locations = {}
        self.health = {}



    def add_edge(self, name, location, edge):
        self.edges[name] = edge
        self.locations[name] = location
        self.health[name] = True



    def set_health(self, name, status):
        self.health[name] = status



    def route(self, user_location):
        nearest_edge = None
        minimum_distance = float("inf")


        for name, edge in self.edges.items():

            if not self.health[name]:
                continue

            distance = calculate_distance(
                user_location,
                self.locations[name]
            )

            if distance < minimum_distance:
                minimum_distance = distance
                nearest_edge = edge


        return nearest_edge

    def get_content_with_details(
        self,
        user_location,
        content_id
    ):

        while True:
            edge = self.route(user_location)

            if edge is None:
                raise RuntimeError(
                    "No healthy edge servers available"
                )

            try:
                content, cache_hit = (
                    edge.get_content_with_status(content_id)
                )

                return edge, content, cache_hit

            except ConnectionError:
                self.set_health(edge.name, False)


    def get_content(self, user_location, content_id):

        edge, content, cache_hit = (
            self.get_content_with_details(
                user_location,
                content_id
            )
        )

        return content