from cdn.cache_manager import CacheManager


class EdgeServer:

    def __init__(self, name, origin, capacity=3, ttl=60):
        self.name = name
        self.origin = origin
        self.cache = CacheManager(capacity, ttl)



        def get_content(self, content_id):

            content = self.cache.get(content_id)

            if content is not None:
                print(f"[{self.name}] CACHE HIT: {content_id}")
                return content

            print(f"[{self.name}] CACHE MISS: {content_id}")

            content = self.origin.get_content(content_id)

            self.cache.set(content_id, content)

            return content
        