// import { useState } from 'react'
// import reactLogo from './assets/react.svg'
// import viteLogo from '/vite.svg'
// import './App.css'

// function App() {
//   const [count, setCount] = useState(0)

//   return (
//     <>
//       <div>
//         <a href="https://vite.dev" target="_blank">
//           <img src={viteLogo} className="logo" alt="Vite logo" />
//         </a>
//         <a href="https://react.dev" target="_blank">
//           <img src={reactLogo} className="logo react" alt="React logo" />
//         </a>
//       </div>
//       <h1>Vite + React</h1>
//       <div className="card">
//         <button onClick={() => setCount((count) => count + 1)}>
//           count is {count}
//         </button>
//         <p>
//           Edit <code>src/App.jsx</code> and save to test HMR
//         </p>
//       </div>
//       <p className="read-the-docs">
//         Click on the Vite and React logos to learn more
//       </p>
//     </>
//   )
// }

// export default App

import React, { useState, useCallback } from "react";
import Grid from "./components/Grid";
import Controls from "./components/Controls";
import "./App.css";

function App() {
  const GRID_SIZE = 20;

  // Initialize empty grid
  const createEmptyGrid = () => {
    return Array(GRID_SIZE)
      .fill()
      .map(() => Array(GRID_SIZE).fill(0));
  };

  // State management
  const [grid, setGrid] = useState(createEmptyGrid);
  const [start, setStart] = useState([1, 1]);
  const [goal, setGoal] = useState([18, 18]);
  const [path, setPath] = useState(null);
  const [visited, setVisited] = useState([]);
  const [showVisited, setShowVisited] = useState(true);
  const [pathResult, setPathResult] = useState(null);
  const [isCalculating, setIsCalculating] = useState(false);
  const [mode, setMode] = useState("obstacle"); // 'obstacle', 'start', 'goal'

  // Handle cell clicks
  const handleCellClick = useCallback(
    (row, col) => {
      if (mode === "obstacle") {
        // Toggle obstacle
        setGrid((prevGrid) => {
          const newGrid = prevGrid.map((r) => [...r]);
          // Don't place obstacle on start or goal
          if (
            (row === start[0] && col === start[1]) ||
            (row === goal[0] && col === goal[1])
          ) {
            return newGrid;
          }
          newGrid[row][col] = newGrid[row][col] === 0 ? 1 : 0;
          return newGrid;
        });
      } else if (mode === "start") {
        setStart([row, col]);
        // Ensure start position is not an obstacle
        setGrid((prevGrid) => {
          const newGrid = prevGrid.map((r) => [...r]);
          newGrid[row][col] = 0;
          return newGrid;
        });
      } else if (mode === "goal") {
        setGoal([row, col]);
        // Ensure goal position is not an obstacle
        setGrid((prevGrid) => {
          const newGrid = prevGrid.map((r) => [...r]);
          newGrid[row][col] = 0;
          return newGrid;
        });
      }

      // Clear previous path when grid changes
      setPath(null);
      setVisited([]);
      setPathResult(null);
    },
    [mode, start, goal]
  );

  // Handle right-click to cycle through start/goal placement
  const handleCellRightClick = useCallback(
    (row, col) => {
      if (row === start[0] && col === start[1]) {
        // If clicking on start, switch to goal mode
        setMode("goal");
      } else if (row === goal[0] && col === goal[1]) {
        // If clicking on goal, switch to obstacle mode
        setMode("obstacle");
      } else {
        // If clicking elsewhere, set as start if in start mode, goal if in goal mode
        if (mode === "start" || mode === "obstacle") {
          setStart([row, col]);
          setMode("goal");
        } else {
          setGoal([row, col]);
          setMode("obstacle");
        }

        // Ensure position is not an obstacle
        setGrid((prevGrid) => {
          const newGrid = prevGrid.map((r) => [...r]);
          newGrid[row][col] = 0;
          return newGrid;
        });
      }

      // Clear previous path
      setPath(null);
      setVisited([]);
      setPathResult(null);
    },
    [start, goal, mode]
  );

  // Find path using Python backend A* algorithm
  const findPath = useCallback(async () => {
    setIsCalculating(true);

    try {
      // Prepare obstacles data
      const obstacles = [];
      for (let row = 0; row < GRID_SIZE; row++) {
        for (let col = 0; col < GRID_SIZE; col++) {
          if (grid[row][col] === 1) {
            obstacles.push({ row, col });
          }
        }
      }

      // Send request to Python backend
      // const response = await fetch("http://localhost:5000/api/pathfind", {
      const response = await fetch("http://localhost:5001/api/pathfind", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          obstacles,
          start: { row: start[0], col: start[1] },
          goal: { row: goal[0], col: goal[1] },
        }),
      });

      const result = await response.json();

      if (result.success) {
        setPath(result.path);
        setVisited(result.visited);
        setPathResult(result);
      } else {
        setPath(null);
        setVisited([]);
        setPathResult(result);
      }
    } catch (error) {
      console.error("Error calling Python backend:", error);
      setPathResult({ success: false, error: "Failed to connect to backend" });
    } finally {
      setIsCalculating(false);
    }
  }, [grid, start, goal]);

  // Reset grid
  const resetGrid = useCallback(() => {
    setGrid(createEmptyGrid());
    setStart([1, 1]);
    setGoal([18, 18]);
    setPath(null);
    setVisited([]);
    setPathResult(null);
    setMode("obstacle");
  }, []);

  // Toggle visited nodes visibility
  const toggleVisited = useCallback(() => {
    setShowVisited((prev) => !prev);
  }, []);

  return (
    <div className="min-h-screen bg-gray-100 p-4">
      <div className="max-w-7xl mx-auto">
        <header className="text-center mb-8">
          <h1 className="text-4xl font-bold text-gray-800 mb-2">
            Interactive A* Pathfinding Algorithm
          </h1>
          <p className="text-lg text-gray-600">
            Click to place obstacles, right-click to set start/goal positions,
            then find the shortest path!
          </p>
        </header>

        <div className="flex flex-col lg:flex-row gap-8 justify-center items-start">
          {/* Grid Section */}
          <div className="flex flex-col items-center">
            <div className="mb-4">
              <div className="flex gap-2 mb-2">
                <button
                  onClick={() => setMode("obstacle")}
                  className={`px-3 py-1 rounded text-sm ${
                    mode === "obstacle"
                      ? "bg-black text-white"
                      : "bg-gray-200 text-gray-700 hover:bg-gray-300"
                  }`}
                >
                  Place Obstacles
                </button>
                <button
                  onClick={() => setMode("start")}
                  className={`px-3 py-1 rounded text-sm ${
                    mode === "start"
                      ? "bg-green-500 text-white"
                      : "bg-gray-200 text-gray-700 hover:bg-gray-300"
                  }`}
                >
                  Set Start
                </button>
                <button
                  onClick={() => setMode("goal")}
                  className={`px-3 py-1 rounded text-sm ${
                    mode === "goal"
                      ? "bg-red-500 text-white"
                      : "bg-gray-200 text-gray-700 hover:bg-gray-300"
                  }`}
                >
                  Set Goal
                </button>
              </div>
              <div className="text-sm text-gray-600 text-center">
                Current mode:{" "}
                <strong>
                  {mode === "obstacle"
                    ? "Place Obstacles"
                    : mode === "start"
                    ? "Set Start"
                    : "Set Goal"}
                </strong>
              </div>
            </div>

            <Grid
              grid={grid}
              start={start}
              goal={goal}
              path={path}
              visited={visited}
              onCellClick={handleCellClick}
              onCellRightClick={handleCellRightClick}
              showVisited={showVisited}
            />
          </div>

          {/* Controls Section */}
          <div className="w-full lg:w-80">
            <Controls
              onReset={resetGrid}
              onFindPath={findPath}
              onToggleVisited={toggleVisited}
              showVisited={showVisited}
              pathResult={pathResult}
              isCalculating={isCalculating}
            />
          </div>
        </div>

        {/* Algorithm Information */}
        <div className="mt-12 bg-white p-6 rounded-lg shadow-lg max-w-4xl mx-auto">
          <h2 className="text-2xl font-bold mb-4 text-gray-800">
            About A* Pathfinding Algorithm
          </h2>
          <div className="grid md:grid-cols-2 gap-6 text-gray-700">
            <div>
              <h3 className="font-semibold mb-2">How it works:</h3>
              <ul className="space-y-1 text-sm">
                <li>• Uses Manhattan distance as heuristic function</li>
                <li>• Maintains open and closed lists for efficient search</li>
                <li>• Explores nodes with lowest f-cost (g + h) first</li>
                <li>• Guarantees shortest path in grid-based navigation</li>
                <li>
                  • Balances between Dijkstra's accuracy and Greedy's speed
                </li>
              </ul>
            </div>
            <div>
              <h3 className="font-semibold mb-2">Features:</h3>
              <ul className="space-y-1 text-sm">
                <li>• Real-time pathfinding visualization</li>
                <li>• Interactive obstacle placement</li>
                <li>• Shows explored nodes (visited areas)</li>
                <li>• Displays optimal path in yellow</li>
                <li>• Performance statistics and efficiency metrics</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
