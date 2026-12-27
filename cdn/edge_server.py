from cdn.cache_manager import CacheManager



class EdgeServer:


    def __init__(self, name, origin, capacity=3, ttl=60):
        self.name = name
        self.origin = origin
        self.cache = CacheManager(capacity, ttl)



    def get_content_with_status(self, content_id):

        content = self.cache.get(content_id)

        if content is not None:
            print(f"Cache HIT at {self.name}")
            return content, True

        print(f"Cache MISS at {self.name}")

        content = self.origin.get_content(content_id)

        self.cache.set(content_id, content)

        return content, False


    def get_content(self, content_id):

        content, cache_hit = self.get_content_with_status(
            content_id
        )

        return content

    def invalidate_cache(self, content_id):
        self.cache.invalidate(content_id)



    def clear_cache(self):
        self.cache.clear()



if __name__ == "__main__":

    class DummyOrigin:

        def get_content(self, content_id):
            return f"Data for {content_id}"

    origin = DummyOrigin()

    delhi = EdgeServer("Delhi", origin)
    mumbai = EdgeServer("Mumbai", origin)

    print(delhi.get_content("video1"))
    print(delhi.get_content("video1"))

    print(mumbai.get_content("video1"))

    delhi.invalidate_cache("video1")

    print(delhi.get_content("video1"))