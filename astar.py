import heapq
import pygame
from collections import deque
import time

def h_manhattan(p1, p2):
    """Calculates Manhattan Distance heuristic: |x1 - x2| + |y1 - y2|."""
    x1, y1 = p1
    x2, y2 = p2
    return abs(x1 - x2) + abs(y1 - y2)

def reconstruct_path(node, draw, speed=0.01):
    """Reconstructs and colors the shortest path from start to goal."""
    count = 0
    while node.parent:
        node = node.parent
        if not node.is_start():
            node.make_path()
            count += 1
            draw()
            if speed > 0: time.sleep(speed)
    return count

def a_star(draw, grid, start, goal, speed=0.01):
    """
    Implements the A* Search Algorithm.
    A* is an informed search algorithm that uses both the actual distance
    from the start (g) and an estimated distance to the goal (h).
    f(n) = g(n) + h(n)
    
    Visualization:
    - YELLOW: Open Set (nodes discovered but not yet fully explored)
    - GRAY: Closed Set (nodes that have been fully processed)
    - BLUE: Final path from start to goal
    """
    # count is used to break ties in the priority queue (heapq)
    # If two nodes have the same f_score, the one discovered first (smaller count) is chosen.
    count = 0 
    
    # open_set stores tuples: (f_score, tie_breaker, node)
    open_set = []
    heapq.heappush(open_set, (0, count, start))
    
    # g(n): Actual cost to reach node n from the start
    start.g = 0
    # f(n): g(n) + h(n)
    start.f = h_manhattan(start.get_pos(), goal.get_pos())
    
    # Track nodes in open_set for O(1) membership check
    open_set_hash = {start} 
    
    nodes_explored = 0
    start_time = time.time()

    while open_set:
        # Allow the user to quit during the search process
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return False

        # Extract node with the lowest f_score
        current = heapq.heappop(open_set)[2]
        open_set_hash.remove(current)

        # Goal Reached!
        if current == goal:
            path_len = reconstruct_path(goal, draw, speed)
            return True, nodes_explored, time.time() - start_time, path_len

        # Check all neighboring cells
        for neighbor in current.neighbors:
            # Assume each step has a cost of 1
            temp_g_score = current.g + 1

            # If this new path to the neighbor is shorter than the previously found one
            if temp_g_score < neighbor.g:
                neighbor.parent = current
                neighbor.g = temp_g_score
                # h(n) is the Manhattan distance heuristic
                neighbor.h = h_manhattan(neighbor.get_pos(), goal.get_pos())
                neighbor.f = neighbor.g + neighbor.h
                
                # Add discovered node to the open set
                if neighbor not in open_set_hash:
                    count += 1
                    heapq.heappush(open_set, (neighbor.f, count, neighbor))
                    open_set_hash.add(neighbor)
                    if not neighbor.is_goal():
                        neighbor.make_open() # Color Yellow
        
        # Redraw grid to show search animation
        draw()
        if speed > 0: time.sleep(speed)
        nodes_explored += 1

        # Finished exploring this node
        if current != start:
            current.make_closed() # Color Gray

    return False, nodes_explored, time.time() - start_time, 0

def bfs(draw, grid, start, goal, speed=0.01):
    """
    Implements Breadth-First Search (BFS).
    Explores layer by layer.
    """
    queue = deque([start])
    visited = {start}
    nodes_explored = 0
    start_time = time.time()

    while queue:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return False

        current = queue.popleft()
        
        if current == goal:
            path_len = reconstruct_path(goal, draw, speed)
            return True, nodes_explored, time.time() - start_time, path_len

        for neighbor in current.neighbors:
            if neighbor not in visited:
                neighbor.parent = current
                visited.add(neighbor)
                queue.append(neighbor)
                if not neighbor.is_goal():
                    neighbor.make_open()
        
        draw()
        if speed > 0: time.sleep(speed)
        nodes_explored += 1

        if current != start:
            current.make_closed()

    return False, nodes_explored, time.time() - start_time, 0
