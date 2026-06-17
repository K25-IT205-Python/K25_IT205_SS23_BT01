import math

def calculate_distance(lat1, lon1, lat2, lon2):
    lat = lat1 - lat2
    lon = lon1 - lon2
    distant = math.sqrt(lat**2 + lon**2) * 111

    return distant