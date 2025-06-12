import React from "react";

const Controls = ({
  onReset,
  onFindPath,
  onToggleVisited,
  showVisited,
  pathResult,
  isCalculating,
}) => {
  return (
    <div className="bg-white p-6 rounded-lg shadow-lg">
      <h2 className="text-xl font-bold mb-4 text-gray-800">Controls</h2>

      <div className="space-y-4">
        {/* Action Buttons */}
        <div className="flex flex-wrap gap-3">
          <button
            onClick={onFindPath}
            disabled={isCalculating}
            className="px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors"
          >
            {isCalculating ? "Calculating..." : "Find Path"}
          </button>

          <button
            onClick={onReset}
            className="px-4 py-2 bg-gray-500 text-white rounded hover:bg-gray-600 transition-colors"
          >
            Reset Grid
          </button>

          <button
            onClick={onToggleVisited}
            className={`px-4 py-2 rounded transition-colors ${
              showVisited
                ? "bg-purple-500 text-white hover:bg-purple-600"
                : "bg-gray-300 text-gray-700 hover:bg-gray-400"
            }`}
          >
            {showVisited ? "Hide Visited" : "Show Visited"}
          </button>
        </div>

        {/* Instructions */}
        <div className="bg-gray-50 p-4 rounded">
          <h3 className="font-semibold mb-2">Instructions:</h3>
          <ul className="text-sm space-y-1 text-gray-700">
            <li>
              • <strong>Left click:</strong> Toggle obstacles (black squares)
            </li>
            <li>
              • <strong>Right click:</strong> Set start (green) or goal (red)
              position
            </li>
            <li>
              • <strong>Find Path:</strong> Run A* algorithm to find shortest
              path
            </li>
            <li>
              • <strong>Reset:</strong> Clear all obstacles and reset positions
            </li>
          </ul>
        </div>

        {/* Legend */}
        <div className="bg-gray-50 p-4 rounded">
          <h3 className="font-semibold mb-2">Legend:</h3>
          <div className="grid grid-cols-2 gap-2 text-sm">
            <div className="flex items-center gap-2">
              <div className="w-4 h-4 bg-green-500 border"></div>
              <span>Start</span>
            </div>
            <div className="flex items-center gap-2">
              <div className="w-4 h-4 bg-red-500 border"></div>
              <span>Goal</span>
            </div>
            <div className="flex items-center gap-2">
              <div className="w-4 h-4 bg-black border"></div>
              <span>Obstacle</span>
            </div>
            <div className="flex items-center gap-2">
              <div className="w-4 h-4 bg-white border border-gray-300"></div>
              <span>Free Space</span>
            </div>
            <div className="flex items-center gap-2">
              <div className="w-4 h-4 bg-yellow-400 border"></div>
              <span>Path</span>
            </div>
            <div className="flex items-center gap-2">
              <div className="w-4 h-4 bg-blue-200 border"></div>
              <span>Visited</span>
            </div>
          </div>
        </div>

        {/* Results */}
        {pathResult && (
          <div className="bg-blue-50 p-4 rounded">
            <h3 className="font-semibold mb-2">A* Algorithm Results:</h3>
            <div className="text-sm space-y-1">
              <div>
                <strong>Path Found:</strong> {pathResult.success ? "Yes" : "No"}
              </div>
              {pathResult.success && (
                <>
                  <div>
                    <strong>Path Length:</strong> {pathResult.path?.length || 0}{" "}
                    steps
                  </div>
                  <div>
                    <strong>Path Cost:</strong>{" "}
                    {(pathResult.path?.length || 1) - 1}
                  </div>
                </>
              )}
              <div>
                <strong>Nodes Visited:</strong>{" "}
                {pathResult.visited?.length || 0}
              </div>
              {pathResult.path && (
                <div>
                  <strong>Efficiency:</strong>{" "}
                  {(
                    ((pathResult.visited?.length || 0) /
                      (20 * 20 - pathResult.obstacles || 400)) *
                    100
                  ).toFixed(1)}
                  % of free space explored
                </div>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

export default Controls;
