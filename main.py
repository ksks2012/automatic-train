from simulate import generate_terrain, threshold_flood, bfs_flood, calculate_flood_area
from visualize import plot_simulation

def main():
    # Generate terrain
    terrain = generate_terrain(100, 100)
    
    # Threshold flood simulation
    water_level = 5.0
    flooded = threshold_flood(terrain, water_level)
    area = calculate_flood_area(flooded)
    print(f"Threshold Flood: Flooded area = {area:.2f}%")
    plot_simulation(terrain, flooded, water_level, "Threshold Flood")
    
    # BFS dynamic simulation
    start_points = [(50, 50)]  # Start from the center
    flooded_bfs = bfs_flood(terrain, start_points)
    area_bfs = calculate_flood_area(flooded_bfs)
    print(f"BFS Flood: Flooded area = {area_bfs:.2f}%")
    plot_simulation(terrain, flooded_bfs, title="BFS Flood")

if __name__ == "__main__":
    main()