#!/usr/bin/env python3
"""
Grid Generator for A* Pathfinding
Provides utilities to create and manage grids for pathfinding demonstrations.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from typing import Tuple, Optional

class GridGenerator:
    """Generates grids for pathfinding algorithms."""
    
    def __init__(self, default_size: Tuple[int, int] = (20, 20)):
        """
        Initialize grid generator.
        
        Args:
            default_size: Default grid size (rows, cols)
        """
        self.default_size = default_size
        self.obstacle_probability = 0.3
    
    def create_empty_grid(self, size: Optional[Tuple[int, int]] = None) -> np.ndarray:
        """
        Create an empty grid (all free spaces).
        
        Args:
            size: Grid size (rows, cols). Uses default if None.
            
        Returns:
            2D numpy array filled with zeros
        """
        if size is None:
            size = self.default_size
        
        return np.zeros(size, dtype=int)
    
    def create_random_grid(self, size: Optional[Tuple[int, int]] = None, 
                          obstacle_prob: float = 0.3) -> np.ndarray:
        """
        Create a random grid with obstacles.
        
        Args:
            size: Grid size (rows, cols). Uses default if None.
            obstacle_prob: Probability of each cell being an obstacle
            
        Returns:
            2D numpy array with random obstacles
        """
        if size is None:
            size = self.default_size
        
        grid = np.random.random(size) < obstacle_prob
        return grid.astype(int)
    
    def create_sample_grid(self) -> np.ndarray:
        """
        Create a predefined sample grid with interesting obstacle patterns.
        
        Returns:
            2D numpy array with predefined obstacles
        """
        grid = np.zeros((20, 20), dtype=int)
        
        # Add some walls and obstacles
        # Vertical wall
        grid[5:15, 8] = 1
        grid[5:15, 12] = 1
        
        # Horizontal walls with gaps
        grid[7, 2:8] = 1
        grid[12, 12:18] = 1
        
        # Some scattered obstacles
        obstacles = [(3, 15), (4, 15), (5, 15), (16, 5), (17, 5), (18, 5),
                    (10, 3), (11, 3), (10, 16), (11, 16), (15, 10), (16, 10)]
        
        for row, col in obstacles:
            if 0 <= row < grid.shape[0] and 0 <= col < grid.shape[1]:
                grid[row, col] = 1
        
        # Create a maze-like section
        for i in range(2, 6):
            for j in range(15, 19):
                if (i + j) % 2 == 0:
                    grid[i, j] = 1
        
        return grid
    
    def create_maze_grid(self, size: Optional[Tuple[int, int]] = None) -> np.ndarray:
        """
        Create a maze-like grid.
        
        Args:
            size: Grid size (rows, cols). Uses default if None.
            
        Returns:
            2D numpy array representing a maze
        """
        if size is None:
            size = self.default_size
        
        rows, cols = size
        grid = np.ones((rows, cols), dtype=int)  # Start with all walls
        
        # Create paths using a simple algorithm
        # Make odd positions free spaces
        for i in range(1, rows, 2):
            for j in range(1, cols, 2):
                grid[i, j] = 0
                
                # Randomly connect to neighboring cells
                directions = [(0, 2), (2, 0), (0, -2), (-2, 0)]
                np.random.shuffle(directions)
                
                for dr, dc in directions:
                    new_i, new_j = i + dr, j + dc
                    if (0 < new_i < rows-1 and 0 < new_j < cols-1 and 
                        np.random.random() < 0.3):
                        grid[i + dr//2, j + dc//2] = 0  # Remove wall between cells
        
        return grid
    
    def add_border(self, grid: np.ndarray, thickness: int = 1) -> np.ndarray:
        """
        Add a border of obstacles around the grid.
        
        Args:
            grid: Input grid
            thickness: Thickness of the border
            
        Returns:
            Grid with border added
        """
        result = grid.copy()
        rows, cols = result.shape
        
        # Top and bottom borders
        result[:thickness, :] = 1
        result[rows-thickness:, :] = 1
        
        # Left and right borders
        result[:, :thickness] = 1
        result[:, cols-thickness:] = 1
        
        return result
    
    def create_interactive_grid(self, size: Tuple[int, int] = (20, 20)):
        """
        Create an interactive grid editor for real-time pathfinding.
        
        Args:
            size: Grid size (rows, cols)
        """
        from astar import AStar
        from visualizer import PathfindingVisualizer
        
        grid = np.zeros(size, dtype=int)
        start_pos = None
        goal_pos = None
        
        fig, ax = plt.subplots(figsize=(10, 10))
        plt.subplots_adjust(bottom=0.1)
        
        # Instructions
        fig.suptitle('Interactive A* Pathfinding Demo\n' +
                    'Left: Start | Right: Goal | Middle: Toggle Obstacle | R: Run A* | C: Clear',
                    fontsize=12)
        
        def update_display():
            """Update the grid display."""
            ax.clear()
            
            # Display grid
            ax.imshow(grid, cmap='binary', origin='upper')
            
            # Add grid lines
            for i in range(size[0] + 1):
                ax.axhline(i - 0.5, color='gray', linewidth=0.5)
            for j in range(size[1] + 1):
                ax.axvline(j - 0.5, color='gray', linewidth=0.5)
            
            # Mark start position
            if start_pos:
                circle = patches.Circle((start_pos[1], start_pos[0]), 0.3, 
                                      color='green', alpha=0.8)
                ax.add_patch(circle)
            
            # Mark goal position
            if goal_pos:
                circle = patches.Circle((goal_pos[1], goal_pos[0]), 0.3, 
                                      color='red', alpha=0.8)
                ax.add_patch(circle)
            
            ax.set_xlim(-0.5, size[1] - 0.5)
            ax.set_ylim(-0.5, size[0] - 0.5)
            ax.set_aspect('equal')
            ax.set_xticks(range(size[1]))
            ax.set_yticks(range(size[0]))
            
            plt.draw()
        
        def on_click(event):
            """Handle mouse clicks."""
            nonlocal start_pos, goal_pos
            
            if event.inaxes != ax:
                return
            
            col = int(round(event.xdata))
            row = int(round(event.ydata))
            
            if 0 <= row < size[0] and 0 <= col < size[1]:
                if event.button == 1:  # Left click - set start
                    start_pos = (row, col)
                    grid[row, col] = 0  # Ensure start is free
                elif event.button == 3:  # Right click - set goal
                    goal_pos = (row, col)
                    grid[row, col] = 0  # Ensure goal is free
                elif event.button == 2:  # Middle click - toggle obstacle
                    if (row, col) != start_pos and (row, col) != goal_pos:
                        grid[row, col] = 1 - grid[row, col]
                
                update_display()
        
        def on_key(event):
            """Handle key presses."""
            nonlocal grid, start_pos, goal_pos
            
            if event.key == 'r' and start_pos and goal_pos:
                # Run A* algorithm
                print(f"Running A* from {start_pos} to {goal_pos}")
                astar = AStar(grid)
                path, visited = astar.find_path(start_pos, goal_pos)
                
                if path:
                    print(f"Path found! Length: {len(path)}")
                    # Visualize result in new window
                    visualizer = PathfindingVisualizer()
                    visualizer.visualize_pathfinding(grid, start_pos, goal_pos, path, visited)
                else:
                    print("No path found!")
                    
            elif event.key == 'c':
                # Clear grid
                grid.fill(0)
                start_pos = None
                goal_pos = None
                update_display()
        
        # Connect event handlers
        fig.canvas.mpl_connect('button_press_event', on_click)
        fig.canvas.mpl_connect('key_press_event', on_key)
        
        # Initial display
        update_display()
        plt.show()
    
    def save_grid(self, grid: np.ndarray, filename: str):
        """
        Save grid to a file.
        
        Args:
            grid: Grid to save
            filename: Output filename
        """
        np.savetxt(filename, grid, fmt='%d')
        print(f"Grid saved to {filename}")
    
    def load_grid(self, filename: str) -> np.ndarray:
        """
        Load grid from a file.
        
        Args:
            filename: Input filename
            
        Returns:
            Loaded grid
        """
        grid = np.loadtxt(filename, dtype=int)
        print(f"Grid loaded from {filename}")
        return grid
