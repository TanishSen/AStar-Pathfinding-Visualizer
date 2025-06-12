import React from "react";

const Grid = ({
  grid,
  start,
  goal,
  path,
  visited,
  onCellClick,
  onCellRightClick,
  showVisited = true,
}) => {
  const rows = grid.length;
  const cols = grid[0].length;

  const getCellClass = (row, col) => {
    const baseClasses =
      "w-6 h-6 border border-gray-300 cursor-pointer transition-colors duration-200";

    // Check if cell is start position
    if (start && start[0] === row && start[1] === col) {
      return `${baseClasses} bg-green-500 hover:bg-green-600`;
    }

    // Check if cell is goal position
    if (goal && goal[0] === row && goal[1] === col) {
      return `${baseClasses} bg-red-500 hover:bg-red-600`;
    }

    // Check if cell is in path
    if (path && path.some(([r, c]) => r === row && c === col)) {
      return `${baseClasses} bg-yellow-400 hover:bg-yellow-500`;
    }

    // Check if cell was visited during search
    if (
      showVisited &&
      visited &&
      visited.some(([r, c]) => r === row && c === col)
    ) {
      return `${baseClasses} bg-blue-200 hover:bg-blue-300`;
    }

    // Check if cell is obstacle
    if (grid[row][col] === 1) {
      return `${baseClasses} bg-black hover:bg-gray-800`;
    }

    // Free space
    return `${baseClasses} bg-white hover:bg-gray-100`;
  };

  const handleCellClick = (row, col, event) => {
    event.preventDefault();
    if (event.type === "click") {
      onCellClick(row, col);
    } else if (event.type === "contextmenu") {
      onCellRightClick(row, col);
    }
  };

  return (
    <div className="inline-block border-2 border-gray-400 bg-gray-100 p-2">
      <div
        className="grid gap-0"
        style={{ gridTemplateColumns: `repeat(${cols}, minmax(0, 1fr))` }}
      >
        {Array.from({ length: rows }, (_, row) =>
          Array.from({ length: cols }, (_, col) => (
            <div
              key={`${row}-${col}`}
              className={getCellClass(row, col)}
              onClick={(e) => handleCellClick(row, col, e)}
              onContextMenu={(e) => handleCellClick(row, col, e)}
              title={`(${row}, ${col})`}
            />
          ))
        )}
      </div>
    </div>
  );
};

export default Grid;
