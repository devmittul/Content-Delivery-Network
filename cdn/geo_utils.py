from math import radians, sin, cos, sqrt, atan2


EARTH_RADIUS = 6371



LOCATIONS = {
    "jaipur": (26.9124, 75.7873),
    "delhi": (28.6139, 77.2090),
    "mumbai": (19.0760, 72.8777),
    "bengaluru": (12.9716, 77.5946),
    "singapore": (1.3521, 103.8198),
    "london": (51.5074, -0.1278),
    "new_york": (40.7128, -74.0060),
    "dubai": (25.2048, 55.2708),
}



def calculate_distance(location1, location2):
    lat1, lon1 = location1
    lat2, lon2 = location2

    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)

    lat1 = radians(lat1)
    lat2 = radians(lat2)

    a = (
        sin(dlat / 2) ** 2 + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2)

    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    

    return EARTH_RADIUS * c