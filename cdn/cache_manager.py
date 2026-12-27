
from collections import OrderedDict
from time import monotonic



class CacheManager:

    def __init__(self, capacity=3, ttl=60, clock=None):
        self.capacity = capacity
        self.ttl = ttl
        self.cache = OrderedDict()
        self.clock = clock or monotonic



    def set(self, key, value):

        self._remove_expired()

        if key in self.cache:
            del self.cache[key]


        elif len(self.cache) >= self.capacity:
            self.cache.popitem(last=False)

        expiry = self.clock() + self.ttl

        self.cache[key] = (value,expiry)


    def get(self, key):

        self._remove_expired()

        if key not in self.cache:
            return None

        value ,expired = self.cache[key]

        self.cache.move_to_end(key)

        return value



    def _remove_expired(self):

        current_time = self.clock()

        expired_keys = [key for key, (value, expiry) in self.cache.items() if current_time >= expiry]

        for key in expired_keys:
            del self.cache[key]


    def invalidate(self,key):
        self.cache.pop(key,None)



    def clear(self):
        self.cache.clear()





if __name__ == "__main__":

    cache = CacheManager(capacity=3, ttl=60)

    cache.set("A", "Data A")
    cache.set("B", "Data B")
    cache.set("C", "Data C")

    print(cache.get("A"))

    cache.set("D", "Data D")

    print(cache.get("B"))
    print(cache.get("C"))
    print(cache.get("D"))




    