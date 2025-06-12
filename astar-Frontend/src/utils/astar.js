/**
 * A* Pathfinding Algorithm Implementation in JavaScript
 */

class Node {
  constructor(position, gCost = 0, hCost = 0, parent = null) {
    this.position = position;
    this.gCost = gCost;
    this.hCost = hCost;
    this.fCost = gCost + hCost;
    this.parent = parent;
  }
}

export class AStar {
  constructor(grid) {
    this.grid = grid;
    this.rows = grid.length;
    this.cols = grid[0].length;
    this.directions = [
      [-1, 0],
      [1, 0],
      [0, -1],
      [0, 1], // up, down, left, right
    ];
  }

  manhattanDistance(pos1, pos2) {
    return Math.abs(pos1[0] - pos2[0]) + Math.abs(pos1[1] - pos2[1]);
  }

  isValidPosition(position) {
    const [row, col] = position;
    return (
      row >= 0 &&
      row < this.rows &&
      col >= 0 &&
      col < this.cols &&
      this.grid[row][col] === 0
    );
  }

  getNeighbors(position) {
    const neighbors = [];
    const [row, col] = position;

    for (const [dr, dc] of this.directions) {
      const newRow = row + dr;
      const newCol = col + dc;
      const newPosition = [newRow, newCol];

      if (this.isValidPosition(newPosition)) {
        neighbors.push(newPosition);
      }
    }

    return neighbors;
  }

  reconstructPath(node) {
    const path = [];
    let current = node;

    while (current !== null) {
      path.push(current.position);
      current = current.parent;
    }

    return path.reverse();
  }

  findPath(start, goal) {
    if (!this.isValidPosition(start)) {
      return { path: null, visited: [], success: false };
    }

    if (!this.isValidPosition(goal)) {
      return { path: null, visited: [], success: false };
    }

    const openList = [];
    const closedSet = new Set();
    const openDict = new Map();
    const visitedNodes = new Set();

    const startNode = new Node(start, 0, this.manhattanDistance(start, goal));
    openList.push(startNode);
    openDict.set(start.toString(), startNode);

    while (openList.length > 0) {
      // Find node with lowest f_cost
      let currentNode = openList[0];
      let currentIndex = 0;

      for (let i = 1; i < openList.length; i++) {
        if (openList[i].fCost < currentNode.fCost) {
          currentNode = openList[i];
          currentIndex = i;
        }
      }

      // Remove current node from open list
      openList.splice(currentIndex, 1);
      openDict.delete(currentNode.position.toString());

      // Add to closed set and visited nodes
      closedSet.add(currentNode.position.toString());
      visitedNodes.add(currentNode.position.toString());

      // Check if we reached the goal
      if (
        currentNode.position[0] === goal[0] &&
        currentNode.position[1] === goal[1]
      ) {
        const path = this.reconstructPath(currentNode);
        const visited = Array.from(visitedNodes).map((pos) =>
          pos.split(",").map(Number)
        );
        return { path, visited, success: true };
      }

      // Explore neighbors
      const neighbors = this.getNeighbors(currentNode.position);

      for (const neighborPos of neighbors) {
        const neighborKey = neighborPos.toString();

        if (closedSet.has(neighborKey)) {
          continue;
        }

        const tentativeGCost = currentNode.gCost + 1;
        const hCost = this.manhattanDistance(neighborPos, goal);

        if (openDict.has(neighborKey)) {
          const neighborNode = openDict.get(neighborKey);
          if (tentativeGCost < neighborNode.gCost) {
            neighborNode.gCost = tentativeGCost;
            neighborNode.fCost = tentativeGCost + hCost;
            neighborNode.parent = currentNode;
          }
        } else {
          const neighborNode = new Node(
            neighborPos,
            tentativeGCost,
            hCost,
            currentNode
          );
          openList.push(neighborNode);
          openDict.set(neighborKey, neighborNode);
        }
      }
    }

    // No path found
    const visited = Array.from(visitedNodes).map((pos) =>
      pos.split(",").map(Number)
    );
    return { path: null, visited, success: false };
  }
}
