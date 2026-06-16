import random

def generate_maze(grid, start_node=None, goal_node=None):
    """
    Generates a 'perfect' maze using DFS Recursive Backtracking.
    A perfect maze has no loops and exactly one path between any two points.
    """
    rows = len(grid)
    cols = len(grid[0])
    
    # Step 1: Initialize the grid as all walls
    for row in grid:
        for node in row:
            if node != start_node and node != goal_node:
                node.make_wall()
            else:
                node.reset()

    # Step 2: DFS algorithm to carve paths through the walls
    visited = set()
    def carve_path(r, c):
        visited.add((r, c))
        # Directions: UP, DOWN, LEFT, RIGHT
        # We move 2 cells at a time to leave walls between paths
        directions = [(0, 2), (0, -2), (2, 0), (-2, 0)]
        random.shuffle(directions)
        
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            # Check boundaries and if already visited
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                # Carve path to the destination cell
                grid[nr][nc].reset()
                # Carve path to the cell in between (the wall)
                grid[r + dr // 2][c + dc // 2].reset()
                # Recursively call DFS from the new cell
                carve_path(nr, nc)

    # Step 3: Start carving from the top-left corner
    carve_path(0, 0)
    
    # Step 4: Restore Start and Goal nodes if they exist
    if start_node:
        start_node.make_start()
    if goal_node:
        goal_node.make_goal()

def random_obstacles(grid, density=0.3, start_node=None, goal_node=None):
    """Randomly places walls in the grid based on a density."""
    for row in grid:
        for node in row:
            if node != start_node and node != goal_node:
                if random.random() < density:
                    node.make_wall()
                else:
                    node.reset()
    if start_node:
        start_node.make_start()
    if goal_node:
        goal_node.make_goal()
