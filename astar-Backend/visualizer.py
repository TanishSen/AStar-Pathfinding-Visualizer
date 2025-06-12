#!/usr/bin/env python3
"""
Pathfinding Visualization Module
Provides visualization capabilities for A* pathfinding algorithm results.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.animation as animation
from matplotlib.colors import ListedColormap
from typing import List, Tuple, Set, Optional
import time

class PathfindingVisualizer:
    """Visualizes pathfinding algorithm results."""
    
    def __init__(self):
        """Initialize the visualizer with color schemes."""
        # Define color scheme
        self.colors = {
            'free': '#FFFFFF',        # White for free spaces
            'obstacle': '#000000',    # Black for obstacles
            'start': '#00FF00',       # Green for start
            'goal': '#FF0000',        # Red for goal
            'path': '#FFD700',        # Gold for final path
            'visited': '#87CEEB',     # Sky blue for visited nodes
            'current': '#FF69B4'      # Hot pink for current node
        }
        
        # Create custom colormap for grid visualization
        self.grid_cmap = ListedColormap([self.colors['free'], self.colors['obstacle']])
    
    def visualize_pathfinding(self, grid: np.ndarray, start: Tuple[int, int], 
                            goal: Tuple[int, int], path: Optional[List[Tuple[int, int]]], 
                            visited_nodes: Set[Tuple[int, int]], 
                            show_visited: bool = True, animated: bool = False):
        """
        Visualize the pathfinding result.
        
        Args:
            grid: 2D grid array
            start: Start position
            goal: Goal position
            path: Found path or None
            visited_nodes: Set of visited nodes during search
            show_visited: Whether to show visited nodes
            animated: Whether to show animated step-by-step visualization
        """
        if animated:
            self._visualize_animated(grid, start, goal, path, visited_nodes)
        else:
            self._visualize_static(grid, start, goal, path, visited_nodes, show_visited)
    
    def _visualize_static(self, grid: np.ndarray, start: Tuple[int, int], 
                         goal: Tuple[int, int], path: Optional[List[Tuple[int, int]]], 
                         visited_nodes: Set[Tuple[int, int]], show_visited: bool = True):
        """Create a static visualization of the pathfinding result."""
        
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))
        
        # Left plot: Original grid with start and goal
        self._plot_grid_base(ax1, grid, start, goal, "Original Grid")
        
        # Right plot: Pathfinding result
        self._plot_pathfinding_result(ax2, grid, start, goal, path, visited_nodes, show_visited)
        
        # Add legend
        self._add_legend(ax2)
        
        # Add statistics
        self._add_statistics_text(fig, grid, path, visited_nodes)
        
        plt.tight_layout()
        plt.show()
    
    def _plot_grid_base(self, ax, grid: np.ndarray, start: Tuple[int, int], 
                       goal: Tuple[int, int], title: str):
        """Plot the base grid with start and goal positions."""
        
        # Display grid
        ax.imshow(grid, cmap=self.grid_cmap, origin='upper', alpha=0.8)
        
        # Add grid lines
        rows, cols = grid.shape
        for i in range(rows + 1):
            ax.axhline(i - 0.5, color='gray', linewidth=0.5, alpha=0.7)
        for j in range(cols + 1):
            ax.axvline(j - 0.5, color='gray', linewidth=0.5, alpha=0.7)
        
        # Mark start position
        start_circle = patches.Circle((start[1], start[0]), 0.4, 
                                    color=self.colors['start'], alpha=0.9, zorder=5)
        ax.add_patch(start_circle)
        
        # Mark goal position
        goal_circle = patches.Circle((goal[1], goal[0]), 0.4, 
                                   color=self.colors['goal'], alpha=0.9, zorder=5)
        ax.add_patch(goal_circle)
        
        ax.set_xlim(-0.5, cols - 0.5)
        ax.set_ylim(-0.5, rows - 0.5)
        ax.set_aspect('equal')
        ax.set_title(title, fontsize=14, fontweight='bold')
        
        # Add coordinate labels
        ax.set_xticks(range(0, cols, max(1, cols//10)))
        ax.set_yticks(range(0, rows, max(1, rows//10)))
    
    def _plot_pathfinding_result(self, ax, grid: np.ndarray, start: Tuple[int, int], 
                               goal: Tuple[int, int], path: Optional[List[Tuple[int, int]]], 
                               visited_nodes: Set[Tuple[int, int]], show_visited: bool = True):
        """Plot the pathfinding result with path and visited nodes."""
        
        # Display base grid
        ax.imshow(grid, cmap=self.grid_cmap, origin='upper', alpha=0.8)
        
        rows, cols = grid.shape
        
        # Add grid lines
        for i in range(rows + 1):
            ax.axhline(i - 0.5, color='gray', linewidth=0.5, alpha=0.7)
        for j in range(cols + 1):
            ax.axvline(j - 0.5, color='gray', linewidth=0.5, alpha=0.7)
        
        # Show visited nodes
        if show_visited and visited_nodes:
            for pos in visited_nodes:
                if pos != start and pos != goal:
                    visited_rect = patches.Rectangle((pos[1] - 0.4, pos[0] - 0.4), 0.8, 0.8,
                                                   color=self.colors['visited'], alpha=0.6, zorder=2)
                    ax.add_patch(visited_rect)
        
        # Show path
        if path:
            # Draw path line
            path_y = [pos[1] for pos in path]
            path_x = [pos[0] for pos in path]
            ax.plot(path_y, path_x, color=self.colors['path'], linewidth=3, 
                   alpha=0.8, zorder=3, marker='o', markersize=4)
            
            # Highlight path cells
            for i, pos in enumerate(path):
                if pos != start and pos != goal:
                    path_rect = patches.Rectangle((pos[1] - 0.3, pos[0] - 0.3), 0.6, 0.6,
                                                color=self.colors['path'], alpha=0.7, zorder=4)
                    ax.add_patch(path_rect)
        
        # Mark start and goal positions (higher z-order to appear on top)
        start_circle = patches.Circle((start[1], start[0]), 0.4, 
                                    color=self.colors['start'], alpha=0.9, zorder=6)
        ax.add_patch(start_circle)
        
        goal_circle = patches.Circle((goal[1], goal[0]), 0.4, 
                                   color=self.colors['goal'], alpha=0.9, zorder=6)
        ax.add_patch(goal_circle)
        
        # Set title based on result
        if path:
            title = f"A* Pathfinding Result - Path Found (Length: {len(path)})"
        else:
            title = "A* Pathfinding Result - No Path Found"
        
        ax.set_xlim(-0.5, cols - 0.5)
        ax.set_ylim(-0.5, rows - 0.5)
        ax.set_aspect('equal')
        ax.set_title(title, fontsize=14, fontweight='bold')
        
        # Add coordinate labels
        ax.set_xticks(range(0, cols, max(1, cols//10)))
        ax.set_yticks(range(0, rows, max(1, rows//10)))
    
    def _add_legend(self, ax):
        """Add legend to the plot."""
        legend_elements = [
            patches.Patch(color=self.colors['free'], label='Free Space'),
            patches.Patch(color=self.colors['obstacle'], label='Obstacle'),
            patches.Patch(color=self.colors['start'], label='Start'),
            patches.Patch(color=self.colors['goal'], label='Goal'),
            patches.Patch(color=self.colors['visited'], label='Visited'),
            patches.Patch(color=self.colors['path'], label='Path')
        ]
        
        ax.legend(handles=legend_elements, loc='center left', bbox_to_anchor=(1, 0.5))
    
    def _add_statistics_text(self, fig, grid: np.ndarray, path: Optional[List[Tuple[int, int]]], 
                           visited_nodes: Set[Tuple[int, int]]):
        """Add statistics text to the figure."""
        stats_text = self._generate_statistics_text(grid, path, visited_nodes)
        fig.text(0.02, 0.02, stats_text, fontsize=10, verticalalignment='bottom',
                bbox=dict(boxstyle='round', facecolor='lightgray', alpha=0.8))
    
    def _generate_statistics_text(self, grid: np.ndarray, path: Optional[List[Tuple[int, int]]], 
                                visited_nodes: Set[Tuple[int, int]]) -> str:
        """Generate statistics text for the visualization."""
        rows, cols = grid.shape
        total_cells = rows * cols
        free_cells = np.sum(grid == 0)
        obstacle_cells = np.sum(grid == 1)
        
        stats = [
            "A* Algorithm Statistics:",
            f"Grid Size: {rows} × {cols} ({total_cells} cells)",
            f"Free Spaces: {free_cells} ({free_cells/total_cells*100:.1f}%)",
            f"Obstacles: {obstacle_cells} ({obstacle_cells/total_cells*100:.1f}%)",
            f"Nodes Visited: {len(visited_nodes)}",
        ]
        
        if path:
            stats.extend([
                f"Path Found: Yes",
                f"Path Length: {len(path)} steps",
                f"Path Cost: {len(path) - 1}",
                f"Search Efficiency: {len(visited_nodes)/free_cells*100:.1f}% of free space explored"
            ])
        else:
            stats.extend([
                f"Path Found: No",
                f"Search Coverage: {len(visited_nodes)/free_cells*100:.1f}% of free space explored"
            ])
        
        return "\n".join(stats)
    
    def _visualize_animated(self, grid: np.ndarray, start: Tuple[int, int], 
                          goal: Tuple[int, int], path: Optional[List[Tuple[int, int]]], 
                          visited_nodes: Set[Tuple[int, int]]):
        """Create an animated visualization showing the search process."""
        
        print("Animated visualization is not implemented in this demo.")
        print("Showing static visualization instead...")
        self._visualize_static(grid, start, goal, path, visited_nodes)
    
    def visualize_grid_only(self, grid: np.ndarray, title: str = "Grid"):
        """
        Visualize just the grid without pathfinding results.
        
        Args:
            grid: 2D grid array
            title: Title for the plot
        """
        fig, ax = plt.subplots(figsize=(8, 8))
        
        # Display grid
        ax.imshow(grid, cmap=self.grid_cmap, origin='upper')
        
        # Add grid lines
        rows, cols = grid.shape
        for i in range(rows + 1):
            ax.axhline(i - 0.5, color='gray', linewidth=0.5)
        for j in range(cols + 1):
            ax.axvline(j - 0.5, color='gray', linewidth=0.5)
        
        ax.set_xlim(-0.5, cols - 0.5)
        ax.set_ylim(-0.5, rows - 0.5)
        ax.set_aspect('equal')
        ax.set_title(title, fontsize=14, fontweight='bold')
        
        # Add simple legend
        legend_elements = [
            patches.Patch(color=self.colors['free'], label='Free Space'),
            patches.Patch(color=self.colors['obstacle'], label='Obstacle')
        ]
        ax.legend(handles=legend_elements, loc='upper right')
        
        plt.tight_layout()
        plt.show()
    
    def compare_algorithms(self, grid: np.ndarray, start: Tuple[int, int], 
                         goal: Tuple[int, int], results: dict):
        """
        Compare results from different pathfinding algorithms.
        
        Args:
            grid: 2D grid array
            start: Start position
            goal: Goal position
            results: Dictionary of algorithm results
        """
        num_algorithms = len(results)
        fig, axes = plt.subplots(1, num_algorithms, figsize=(6 * num_algorithms, 6))
        
        if num_algorithms == 1:
            axes = [axes]
        
        for i, (alg_name, (path, visited)) in enumerate(results.items()):
            ax = axes[i]
            self._plot_pathfinding_result(ax, grid, start, goal, path, visited, True)
            ax.set_title(f"{alg_name}\nPath Length: {len(path) if path else 'No Path'}", 
                        fontsize=12, fontweight='bold')
        
        # Add overall legend
        self._add_legend(axes[-1])
        
        plt.tight_layout()
        plt.show()
    
    def save_visualization(self, grid: np.ndarray, start: Tuple[int, int], 
                         goal: Tuple[int, int], path: Optional[List[Tuple[int, int]]], 
                         visited_nodes: Set[Tuple[int, int]], filename: str):
        """
        Save visualization to file.
        
        Args:
            grid: 2D grid array
            start: Start position
            goal: Goal position
            path: Found path or None
            visited_nodes: Set of visited nodes
            filename: Output filename
        """
        fig, ax = plt.subplots(figsize=(10, 10))
        self._plot_pathfinding_result(ax, grid, start, goal, path, visited_nodes, True)
        self._add_legend(ax)
        
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        plt.close()
        print(f"Visualization saved to {filename}")
