# A* Pathfinding Visualizer

Draw obstacles on a grid and see the shortest path that A* finds. The search runs in Python, and the page is React.

> **This was the first version.** The work continues in **[Pathfinding Visualizer](https://github.com/TanishSen/Pathfinding-Visualizer)**, which adds Dijkstra, BFS, DFS and mazes, and has a [live demo](https://pathfinding-visualizer-tanish.vercel.app).

## How it works

`astar-Backend/astar.py` keeps open cells in a heap, ordered by the steps taken plus the Manhattan distance to the goal. It moves in four directions and returns the path and every cell it visited. The page sends the grid to `POST /api/pathfind` and draws the answer.

| Path | What it holds |
| --- | --- |
| `astar-Backend/astar.py` | The search |
| `astar-Backend/app.py` | Flask API on port 5001 |
| `astar-Backend/main.py` | Draws a search with Matplotlib, without the page |
| `astar-Frontend/` | React page |

## Run it

You need Python 3.9 or newer and Node.js 18 or newer.

```bash
cd astar-Backend
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

In a second terminal:

```bash
cd astar-Frontend
npm install
npm run dev
```
