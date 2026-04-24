import math
import pytest
from app.utils.graph import haversine

def test_haversine_same_point():
    """Test distance between the same points is 0."""
    lat, lon = 40.7128, -74.0060 # NYC
    assert haversine(lat, lon, lat, lon) == 0.0

def test_haversine_known_distance():
    """Test distance between New York and London."""
    # NYC
    lat1, lon1 = 40.7128, -74.0060
    # London
    lat2, lon2 = 51.5074, -0.1278

    distance = haversine(lat1, lon1, lat2, lon2)
    # The actual distance is roughly 5570 km.
    # We test if it is within an acceptable margin.
    assert 5500 < distance < 5650

def test_haversine_symmetry():
    """Test distance A -> B is the same as B -> A."""
    # NYC
    lat1, lon1 = 40.7128, -74.0060
    # London
    lat2, lon2 = 51.5074, -0.1278

    dist1 = haversine(lat1, lon1, lat2, lon2)
    dist2 = haversine(lat2, lon2, lat1, lon1)

    # Due to floating point math, use math.isclose
    assert math.isclose(dist1, dist2, rel_tol=1e-9)

def test_haversine_equator():
    """Test points along the equator."""
    lat1, lon1 = 0.0, 0.0
    lat2, lon2 = 0.0, 90.0

    distance = haversine(lat1, lon1, lat2, lon2)
    # 1/4 of earth circumference ~ 10007 km
    assert 10000 < distance < 10020

def test_haversine_poles():
    """Test distance from North Pole to South Pole."""
    lat1, lon1 = 90.0, 0.0
    lat2, lon2 = -90.0, 0.0

    distance = haversine(lat1, lon1, lat2, lon2)
    # 1/2 of earth circumference ~ 20015 km
    assert 20000 < distance < 20030
