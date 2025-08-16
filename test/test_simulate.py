# tests/test_simulate.py
import pytest
from simulate import threshold_flood, generate_terrain

def test_threshold_flood():
    terrain = generate_terrain(10, 10)
    flooded = threshold_flood(terrain, 5.0)
    assert flooded.shape == terrain.shape
    assert flooded.dtype == bool