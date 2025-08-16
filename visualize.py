import matplotlib.pyplot as plt

def plot_simulation(terrain, flooded, water_level=None, title="Flood Simulation"):
    """Visualize terrain and flooded areas"""
    plt.figure(figsize=(12, 5))
    
    # Terrain map
    plt.subplot(1, 2, 1)
    plt.imshow(terrain, cmap='terrain')
    plt.colorbar(label='Elevation')
    plt.title('Terrain Height')
    
    # Flood map
    plt.subplot(1, 2, 2)
    plt.imshow(terrain, cmap='terrain')
    plt.imshow(flooded, cmap='Blues', alpha=0.5)
    title_str = f'{title} (Water Level: {water_level})' if water_level else title
    plt.title(title_str)
    plt.tight_layout()
    plt.show()