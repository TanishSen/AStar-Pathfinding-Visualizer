#!/usr/bin/env python3
"""
A* Pathfinding Algorithm Implementation
"""

import heapq
import numpy as np
from typing import List, Tuple, Optional, Set

class Node:
    """Represents a node in the A* pathfinding algorithm."""
    
    def __init__(self, position: Tuple[int, int], g_cost: float = 0, h_cost: float = 0, parent=None):
        """
        Initialize a node.
        
        Args:
            position: (row, col) position in the grid
            g_cost: Cost from start node to this node
            h_cost: Heuristic cost from this node to goal
            parent: Parent node in the path
        """
        self.position = position
        self.g_cost = g_cost
        self.h_cost = h_cost
        self.f_cost = g_cost + h_cost
        self.parent = parent
    
    def __lt__(self, other):
        """Compare nodes based on f_cost for priority queue."""
        return self.f_cost < other.f_cost
    
    def __eq__(self, other):
        """Check if two nodes have the same position."""
        if isinstance(other, Node):
            return self.position == other.position
        return False
    
    def __hash__(self):
        """Hash function for using nodes in sets."""
        return hash(self.position)
    
    def __repr__(self):
        """String representation of the node."""
        return f"Node({self.position}, f={self.f_cost:.1f}, g={self.g_cost:.1f}, h={self.h_cost:.1f})"

class AStar:
    """A* pathfinding algorithm implementation."""
    
    def __init__(self, grid: np.ndarray):
        """
        Initialize A* algorithm with a grid.
        
        Args:
            grid: 2D numpy array where 0 = free space, 1 = obstacle
        """
        self.grid = grid
        self.rows, self.cols = grid.shape
        
        # Define movement directions (4-directional: up, down, left, right)
        self.directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        # Optional: Add diagonal movement (8-directional)
        # self.directions = [(-1, 0), (1, 0), (0, -1), (0, 1), 
        #                   (-1, -1), (-1, 1), (1, -1), (1, 1)]
    
    def manhattan_distance(self, pos1: Tuple[int, int], pos2: Tuple[int, int]) -> float:
        """
        Calculate Manhattan distance between two positions.
        
        Args:
            pos1: First position (row, col)
            pos2: Second position (row, col)
            
        Returns:
            Manhattan distance
        """
        return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])
    
    def is_valid_position(self, position: Tuple[int, int]) -> bool:
        """
        Check if a position is valid (within bounds and not an obstacle).
        
        Args:
            position: (row, col) position to check
            
        Returns:
            True if position is valid, False otherwise
        """
        row, col = position
        return (0 <= row < self.rows and 
                0 <= col < self.cols and 
                self.grid[row, col] == 0)
    
    def get_neighbors(self, position: Tuple[int, int]) -> List[Tuple[int, int]]:
        """
        Get valid neighboring positions.
        
        Args:
            position: Current position (row, col)
            
        Returns:
            List of valid neighboring positions
        """
        neighbors = []
        row, col = position
        
        for dr, dc in self.directions:
            new_row, new_col = row + dr, col + dc
            new_position = (new_row, new_col)
            
            if self.is_valid_position(new_position):
                neighbors.append(new_position)
        
        return neighbors
    
    def reconstruct_path(self, node: Node) -> List[Tuple[int, int]]:
        """
        Reconstruct the path from start to goal by following parent pointers.
        
        Args:
            node: Goal node
            
        Returns:
            List of positions representing the path
        """
        path = []
        current = node
        
        while current is not None:
            path.append(current.position)
            current = current.parent
        
        return path[::-1]  # Reverse to get start-to-goal path
    
    def find_path(self, start: Tuple[int, int], goal: Tuple[int, int]) -> Tuple[Optional[List[Tuple[int, int]]], Set[Tuple[int, int]]]:
        """
        Find the shortest path from start to goal using A* algorithm.
        
        Args:
            start: Start position (row, col)
            goal: Goal position (row, col)
            
        Returns:
            Tuple of (path, visited_nodes) where:
            - path: List of positions from start to goal, or None if no path exists
            - visited_nodes: Set of all positions that were visited during search
        """
        # Validate start and goal positions
        if not self.is_valid_position(start):
            print(f"Error: Start position {start} is not valid!")
            return None, set()
        
        if not self.is_valid_position(goal):
            print(f"Error: Goal position {goal} is not valid!")
            return None, set()
        
        # Initialize open and closed lists
        open_list = []  # Priority queue (heap)
        closed_set = set()  # Set of visited positions
        open_dict = {}  # Dictionary for O(1) lookup of nodes in open list
        visited_nodes = set()  # Track all visited nodes for visualization
        
        # Create start node
        start_node = Node(start, g_cost=0, h_cost=self.manhattan_distance(start, goal))
        
        # Add start node to open list
        heapq.heappush(open_list, start_node)
        open_dict[start] = start_node
        
        while open_list:
            # Get node with lowest f_cost
            current_node = heapq.heappop(open_list)
            del open_dict[current_node.position]
            
            # Add to closed set and visited nodes
            closed_set.add(current_node.position)
            visited_nodes.add(current_node.position)
            
            # Check if we reached the goal
            if current_node.position == goal:
                path = self.reconstruct_path(current_node)
                return path, visited_nodes
            
            # Explore neighbors
            for neighbor_pos in self.get_neighbors(current_node.position):
                # Skip if already evaluated
                if neighbor_pos in closed_set:
                    continue
                
                # Calculate costs
                tentative_g_cost = current_node.g_cost + 1  # Assuming uniform cost of 1
                h_cost = self.manhattan_distance(neighbor_pos, goal)
                
                # Check if this path to neighbor is better
                if neighbor_pos in open_dict:
                    neighbor_node = open_dict[neighbor_pos]
                    if tentative_g_cost < neighbor_node.g_cost:
                        # Update existing node with better path
                        neighbor_node.g_cost = tentative_g_cost
                        neighbor_node.f_cost = tentative_g_cost + h_cost
                        neighbor_node.parent = current_node
                        heapq.heapify(open_list)  # Re-heapify to maintain order
                else:
                    # Create new node and add to open list
                    neighbor_node = Node(neighbor_pos, tentative_g_cost, h_cost, current_node)
                    heapq.heappush(open_list, neighbor_node)
                    open_dict[neighbor_pos] = neighbor_node
        
        # No path found
        return None, visited_nodes
    
    def print_statistics(self, path: Optional[List[Tuple[int, int]]], visited_nodes: Set[Tuple[int, int]]):
        """
        Print pathfinding statistics.
        
        Args:
            path: Found path or None
            visited_nodes: Set of visited nodes
        """
        print("\nA* Pathfinding Statistics:")
        print("-" * 30)
        
        if path:
            print(f"Path found: Yes")
            print(f"Path length: {len(path)} steps")
            print(f"Path cost: {len(path) - 1}")
        else:
            print(f"Path found: No")
        
        print(f"Nodes visited: {len(visited_nodes)}")
        print(f"Grid size: {self.rows} x {self.cols}")
        print(f"Total free spaces: {np.sum(self.grid == 0)}")
        print(f"Total obstacles: {np.sum(self.grid == 1)}")
