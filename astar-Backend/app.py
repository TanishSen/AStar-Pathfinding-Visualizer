from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
from astar import AStar

app = Flask(__name__)
CORS(app)  # This allows React to connect to Flask

class PathfindingAPI:
    def __init__(self, grid_size=(20, 20)):
        self.grid_size = grid_size
        self.reset_grid()
    
    def reset_grid(self):
        self.grid = np.zeros(self.grid_size, dtype=int)
        self.start = (1, 1)
        self.goal = (18, 18)
    
    def update_grid(self, obstacles):
        self.grid = np.zeros(self.grid_size, dtype=int)
        for obs in obstacles:
            row, col = obs['row'], obs['col']
            if 0 <= row < self.grid_size[0] and 0 <= col < self.grid_size[1]:
                self.grid[row, col] = 1
    
    def find_path(self):
        # Ensure start and goal are not obstacles
        self.grid[self.start[0], self.start[1]] = 0
        self.grid[self.goal[0], self.goal[1]] = 0
        
        astar = AStar(self.grid)
        path, visited = astar.find_path(self.start, self.goal)
        
        # Convert to lists for JSON
        visited_list = [(int(pos[0]), int(pos[1])) for pos in visited]
        path_list = [(int(pos[0]), int(pos[1])) for pos in path] if path else None
        
        return {
            'path': path_list,
            'visited': visited_list,
            'path_length': len(path) if path else 0,
            'nodes_visited': len(visited),
            'success': path is not None
        }

pathfinder = PathfindingAPI()

@app.route('/api/pathfind', methods=['POST'])
def calculate_path():
    try:
        data = request.json
        
        # Update obstacles
        obstacles = data.get('obstacles', [])
        pathfinder.update_grid(obstacles)
        
        # Update start and goal
        if 'start' in data and data['start']:
            start = data['start']
            pathfinder.start = (start['row'], start['col'])
        
        if 'goal' in data and data['goal']:
            goal = data['goal']
            pathfinder.goal = (goal['row'], goal['col'])
        
        # Find path using Python A* implementation
        result = pathfinder.find_path()
        return jsonify(result)
    
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500

@app.route('/api/reset', methods=['POST'])
def reset_grid():
    pathfinder.reset_grid()
    return jsonify({'status': 'success'})

if __name__ == '__main__':
#     app.run(host='0.0.0.0', port=5000, debug=True)
        app.run(host='0.0.0.0', port=5001, debug=True)