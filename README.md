# AI Maze Solver Game

An interactive grid-based maze game where you can either manually solve a maze or watch an AI agent solve it using various search algorithms (A*, BFS, UCS).

## Tech Stack
- Python 3
- Pygame library

## Installation
1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Controls
### Grid Interaction
- **Left Click**: Place a wall.
- **Right Click**: Remove a wall/node.
- **'S'**: Set the start node (Green).
- **'G'**: Set the goal node (Red).

### Game Controls
- **SPACE**: Start the AI to solve the maze.
- **'R'**: Reset the entire grid.
- **'M'**: Generate a random maze (DFS-based).
- **'O'**: Add random obstacles.
- **'4'**: Set grid size to 10x10.
- **'5'**: Set grid size to 20x20 (Default).
- **'C'**: Log performance comparison to console.

### Algorithm Selection
- **'1'**: Switch to A* Search (Heuristic-based).
- **'2'**: Switch to Breadth-First Search (BFS).
- **'3'**: Switch to Uniform Cost Search (UCS).

### Manual Play
- **Arrow Keys**: Move the start node (the player) manually.

## Metrics
The game displays performance metrics after each solve:
- **Nodes Explored**: Total nodes visited by the algorithm.
- **Time Taken**: Time in seconds to find the path.
- **Path Length**: Number of steps in the shortest path found.

## How A* Works in this Game
1. **Heuristic (h)**: We use the Manhattan distance from the current node to the goal.
2. **Cost (g)**: The distance from the start node to the current node.
3. **Total Cost (f)**: `f = g + h`.
4. The algorithm always expands the node with the lowest `f` value from the open set.
5. Once the goal is reached, the path is reconstructed by following parent pointers.
