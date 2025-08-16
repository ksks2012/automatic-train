import numpy as np
from collections import deque

def generate_terrain(rows=100, cols=100, seed=42):
    """Generate random terrain, simulating DEM (height 0-10)"""
    np.random.seed(seed)
    terrain = np.random.uniform(0, 10, (rows, cols))
    # Add simple terrain feature (e.g., central depression)
    x, y = np.ogrid[:rows, :cols]
    terrain += 5 * np.exp(-((x - rows/2)**2 + (y - cols/2)**2) / (rows**2 / 10))
    return terrain

def threshold_flood(terrain, water_level):
    """Simple threshold flood model: mark areas below water level"""
    return terrain <= water_level

def bfs_flood(terrain, start_points, max_steps=100):
    """Dynamic flood simulation: spread from start points using BFS"""
    rows, cols = terrain.shape
    flooded = np.zeros_like(terrain, dtype=bool)
    queue = deque(start_points)  # Start points (row, col)
    steps = 0

    while queue and steps < max_steps:
        steps += 1
        r, c = queue.popleft()
        if 0 <= r < rows and 0 <= c < cols and not flooded[r, c]:
            flooded[r, c] = True
            # Check four neighbors, simulate water flowing to lower or equal height
            for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and terrain[nr, nc] <= terrain[r, c]:
                    queue.append((nr, nc))
    return flooded

def calculate_flood_area(flooded):
    """Calculate flooded area percentage"""
    return np.sum(flooded) / flooded.size * 100