import pygame

# Color constants
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
BLUE = (0, 0, 255)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)

class Node:
    """
    Represents a single cell (node) in the grid.
    Each node stores its position, visual state (color), costs for pathfinding,
    and a reference to its parent for path reconstruction.
    """
    def __init__(self, row, col, width, total_rows):
        self.row = row
        self.col = col
        # (x, y) coordinates for Pygame drawing: x is col, y is row
        self.x = col * width
        self.y = row * width
        self.color = WHITE
        self.neighbors = []
        self.width = width
        self.total_rows = total_rows
        
        # A* Pathfinding Costs:
        # g: Distance from the start node
        # h: Heuristic (estimated distance to the goal)
        # f: Total cost (g + h)
        self.g = float('inf')
        self.h = 0
        self.f = float('inf')
        self.parent = None # Used to backtrack and draw the final path

    def get_pos(self):
        """Returns the (row, col) position."""
        return self.row, self.col

    def is_closed(self):
        """Returns True if the node is in the closed set (Gray)."""
        return self.color == GRAY

    def is_open(self):
        """Returns True if the node is in the open set (Yellow)."""
        return self.color == YELLOW

    def is_wall(self):
        """Returns True if the node is a wall (Black)."""
        return self.color == BLACK

    def is_start(self):
        """Returns True if the node is the start node (Green)."""
        return self.color == GREEN

    def is_goal(self):
        """Returns True if the node is the goal node (Red)."""
        return self.color == RED

    def reset(self):
        """Resets the node to its default empty state."""
        self.color = WHITE
        self.g = float('inf')
        self.h = 0
        self.f = float('inf')
        self.parent = None

    def make_start(self):
        """Sets the node as the start node."""
        self.color = GREEN

    def make_closed(self):
        """Sets the node as closed."""
        self.color = GRAY

    def make_open(self):
        """Sets the node as open."""
        self.color = YELLOW

    def make_wall(self):
        """Sets the node as a wall."""
        self.color = BLACK

    def make_goal(self):
        """Sets the node as the goal node."""
        self.color = RED

    def make_path(self):
        """Sets the node as part of the final path (Blue)."""
        self.color = BLUE

    def draw(self, win):
        """Draws the node onto the Pygame window."""
        pygame.draw.rect(win, self.color, (self.x, self.y, self.width, self.width))

    def update_neighbors(self, grid):
        """Updates the neighbors of this node (up, down, left, right)."""
        self.neighbors = []
        # DOWN
        if self.row < self.total_rows - 1 and not grid[self.row + 1][self.col].is_wall():
            self.neighbors.append(grid[self.row + 1][self.col])
        # UP
        if self.row > 0 and not grid[self.row - 1][self.col].is_wall():
            self.neighbors.append(grid[self.row - 1][self.col])
        # RIGHT
        if self.col < self.total_rows - 1 and not grid[self.row][self.col + 1].is_wall():
            self.neighbors.append(grid[self.row][self.col + 1])
        # LEFT
        if self.col > 0 and not grid[self.row][self.col - 1].is_wall():
            self.neighbors.append(grid[self.row][self.col - 1])

    def __lt__(self, other):
        """Comparator for priority queue (heapq)."""
        return False
