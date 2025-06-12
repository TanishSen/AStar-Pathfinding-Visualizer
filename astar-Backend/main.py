#!/usr/bin/env python3
"""
A* Pathfinding Algorithm Demo
Main entry point for the A* pathfinding visualization application.
"""

import numpy as np
import matplotlib.pyplot as plt
from astar import AStar
from grid_generator import GridGenerator
from visualizer import PathfindingVisualizer

def main():
    """Main function to run the A* pathfinding demo."""
    
    # Create a sample grid with obstacles
    print("A* Pathfinding Algorithm Demo")
    print("=" * 40)
    
    # Initialize grid generator
    grid_gen = GridGenerator()
    
    # Option 1: Use a predefined grid with obstacles
    print("Creating sample grid...")
    grid = grid_gen.create_sample_grid()
    
    # Define start and goal positions
    start = (1, 1)
    goal = (18, 18)
    
    print(f"Start position: {start}")
    print(f"Goal position: {goal}")
    print(f"Grid size: {grid.shape}")
    
    # Initialize A* algorithm
    astar = AStar(grid)
    
    # Find path
    print("\nSearching for path...")
    path, visited_nodes = astar.find_path(start, goal)
    
    if path:
        print(f"Path found! Length: {len(path)} steps")
        print(f"Nodes visited during search: {len(visited_nodes)}")
    else:
        print("No path found!")
    
    # Visualize the result
    print("\nGenerating visualization...")
    visualizer = PathfindingVisualizer()
    visualizer.visualize_pathfinding(grid, start, goal, path, visited_nodes)
    
    # Show interactive grid creation option
    print("\nShowing interactive grid creator...")
    interactive_demo()

def interactive_demo():
    """Demonstrate interactive grid creation and pathfinding."""
    
    # Create an interactive grid
    grid_gen = GridGenerator()
    
    print("\nInteractive Demo:")
    print("- Left click to set start (green)")
    print("- Right click to set goal (red)")
    print("- Middle click to toggle obstacles (black)")
    print("- Press 'r' to run A* algorithm")
    print("- Press 'c' to clear grid")
    print("- Close window to exit")
    
    # Create interactive grid editor
    grid_gen.create_interactive_grid()

if __name__ == "__main__":
    main()
