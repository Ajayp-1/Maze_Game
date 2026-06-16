import pygame
import math
from node import Node, WHITE, BLACK, GRAY, GREEN, RED, YELLOW, BLUE
from astar import a_star, bfs
from maze import generate_maze, random_obstacles

# Constants
DEFAULT_WIDTH = 600 # Reduced from 800
UI_HEIGHT = 75 
pygame.font.init()

def setup_display(width, fullscreen=False):
    """Sets up the window and returns the window and its width."""
    if fullscreen:
        # Get desktop resolution
        info = pygame.display.Info()
        screen_w, screen_h = info.current_w, info.current_h
        # Keep grid square, leave space for UI
        grid_width = min(screen_w, screen_h - UI_HEIGHT)
        win = pygame.display.set_mode((screen_w, screen_h), pygame.FULLSCREEN)
    else:
        grid_width = width
        win = pygame.display.set_mode((grid_width, grid_width + UI_HEIGHT))
    
    pygame.display.set_caption("AI Maze Solver Game")
    return win, grid_width

# Initialize default window
WIN, WIDTH = setup_display(DEFAULT_WIDTH)

# Fonts (Reduced sizes to fit smaller UI and 600px width)
FONT = pygame.font.SysFont("Arial", 14)
TITLE_FONT = pygame.font.SysFont("Arial", 16, bold=True)

def make_grid(rows, width):
    """Creates a 2D list of Node objects."""
    grid = []
    gap = width // rows
    for i in range(rows):
        grid.append([])
        for j in range(rows):
            node = Node(i, j, gap, rows)
            grid[i].append(node)
    return grid

def draw_grid_lines(win, rows, width, offset_x=0, offset_y=0):
    """Draws the grid lines onto the window."""
    gap = width // rows
    for i in range(rows + 1):
        # Horizontal lines
        pygame.draw.line(win, GRAY, (offset_x, offset_y + i * gap), (offset_x + width, offset_y + i * gap))
        # Vertical lines
        pygame.draw.line(win, GRAY, (offset_x + i * gap, offset_y), (offset_x + i * gap, offset_y + width))

def play_sound(sound_type):
    """Placeholder for sound effects."""
    # To use sounds, you would need sound files (e.g., 'solve.wav')
    # and use pygame.mixer.Sound('solve.wav').play()
    pass

def draw(win, grid, rows, width, metrics=None, algo_name="A*", speed=0.01, message=None):
    """Main draw function to render the entire game state."""
    # Get current window size
    screen_w, screen_h = win.get_size()
    
    # Calculate offset to center grid horizontally
    offset_x = (screen_w - width) // 2
    offset_y = 0

    win.fill(WHITE)

    # Draw nodes with offset
    for row in grid:
        for node in row:
            # Temporarily update node position for drawing
            old_x, old_y = node.x, node.y
            node.x += offset_x
            node.y += offset_y
            node.draw(win)
            node.x, node.y = old_x, old_y

    draw_grid_lines(win, rows, width, offset_x, offset_y)

    # UI Panel (Always at the bottom of the screen)
    ui_rect = pygame.Rect(0, screen_h - UI_HEIGHT, screen_w, UI_HEIGHT)
    pygame.draw.rect(win, (240, 240, 240), ui_rect)
    pygame.draw.line(win, BLACK, (0, screen_h - UI_HEIGHT), (screen_w, screen_h - UI_HEIGHT), 2)

    # Display Metrics (Tighter layout)
    y_offset = screen_h - UI_HEIGHT + 5
    algo_text = TITLE_FONT.render(f"Algorithm: {algo_name} | Speed: {speed:.3f}s | Grid: {rows}x{rows}", True, BLACK)
    win.blit(algo_text, (20, y_offset))
    
    if metrics:
        explored, time_taken, path_len = metrics
        metrics_text = FONT.render(
            f"Explored: {explored} | Time: {time_taken:.4f}s | Path: {path_len}", 
            True, BLUE
        )
        win.blit(metrics_text, (20, y_offset + 22))
    elif message:
        msg_text = TITLE_FONT.render(message, True, GREEN)
        win.blit(msg_text, (20, y_offset + 22))

    # Instructions (Compact display)
    instr_text1 = FONT.render("L-Click: Wall | S: Start | G: Goal | SPACE: Solve | [ / ]: Speed", True, BLACK)
    instr_text2 = FONT.render("R: Reset | M: Maze | O: Obstacles | 1-2: Algos | 4/5: Grid | C: Compare | F: Fullscreen", True, BLACK)
    win.blit(instr_text1, (20, y_offset + 38))
    win.blit(instr_text2, (20, y_offset + 54))

    pygame.display.update()

def get_clicked_pos(pos, rows, width, win):
    """Converts pixel position to grid (row, col)."""
    screen_w, screen_h = win.get_size()
    offset_x = (screen_w - width) // 2
    
    gap = width // rows
    x, y = pos # Standard (x, y) from mouse click
    
    # Adjust for horizontal centering
    adj_x = x - offset_x
    adj_y = y
    
    row = adj_y // gap
    col = adj_x // gap
    return row, col

def move_player(grid, player_pos, dr, dc):
    """Moves the player manually and handles collisions."""
    r, c = player_pos
    nr, nc = r + dr, c + dc
    if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
        target_node = grid[nr][nc]
        if not target_node.is_wall():
            return nr, nc
    return r, c

def main(win, width):
    ROWS = 10 # Reduced from 20
    grid = make_grid(ROWS, width)

    start = None
    goal = None
    algo_index = 0
    algorithms = [("A*", a_star), ("BFS", bfs)]
    metrics = None
    message = None
    solve_speed = 0.01
    fullscreen = False
    
    # Store performance history for comparison
    performance_history = {} # {algo_name: (explored, time, path_len)}

    run = True
    while run:
        draw(win, grid, ROWS, width, metrics, algorithms[algo_index][0], solve_speed, message)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            # Mouse Interaction
            if pygame.mouse.get_pressed()[0]: # Left Click
                pos = pygame.mouse.get_pos()
                screen_w, screen_h = win.get_size()
                offset_x = (screen_w - width) // 2
                
                # Check if mouse is within grid bounds
                if offset_x <= pos[0] < offset_x + width and 0 <= pos[1] < width:
                    row, col = get_clicked_pos(pos, ROWS, width, win)
                    if 0 <= row < ROWS and 0 <= col < ROWS:
                        node = grid[row][col]
                        if node != start and node != goal:
                            node.make_wall()
                            message = None
            elif pygame.mouse.get_pressed()[2]: # Right Click (Remove)
                pos = pygame.mouse.get_pos()
                screen_w, screen_h = win.get_size()
                offset_x = (screen_w - width) // 2
                
                if offset_x <= pos[0] < offset_x + width and 0 <= pos[1] < width:
                    row, col = get_clicked_pos(pos, ROWS, width, win)
                    if 0 <= row < ROWS and 0 <= col < ROWS:
                        node = grid[row][col]
                        node.reset()
                        if node == start: start = None
                        if node == goal: goal = None
                        message = None

            # Keyboard Interaction
            if event.type == pygame.KEYDOWN:
                # Fullscreen Toggle
                if event.key == pygame.K_f:
                    fullscreen = not fullscreen
                    win, width = setup_display(DEFAULT_WIDTH, fullscreen)
                    # Re-create grid with new width to maintain visual consistency
                    grid = make_grid(ROWS, width)
                    start, goal, metrics, message = None, None, None, None
                    performance_history = {}

                # Speed Control
                if event.key == pygame.K_LEFTBRACKET: # [
                    solve_speed = max(0, solve_speed - 0.005)
                if event.key == pygame.K_RIGHTBRACKET: # ]
                    solve_speed = min(0.5, solve_speed + 0.005)

                pos = pygame.mouse.get_pos()
                screen_w, screen_h = win.get_size()
                offset_x = (screen_w - width) // 2
                
                if offset_x <= pos[0] < offset_x + width and 0 <= pos[1] < width:
                    row, col = get_clicked_pos(pos, ROWS, width, win)
                    if 0 <= row < ROWS and 0 <= col < ROWS:
                        node = grid[row][col]
                        
                        if event.key == pygame.K_s:
                            if start: start.reset()
                            start = node
                            start.make_start()
                        
                        if event.key == pygame.K_g:
                            if goal: goal.reset()
                            goal = node
                            goal.make_goal()

                # Start Solving
                if event.key == pygame.K_SPACE and start and goal:
                    # Reset algorithm state before running
                    for row in grid:
                        for node in row:
                            node.update_neighbors(grid)
                            if not (node.is_start() or node.is_goal() or node.is_wall()):
                                node.reset()
                    
                    algo_name, algo_func = algorithms[algo_index]
                    play_sound("solve")
                    result = algo_func(lambda: draw(win, grid, ROWS, width, metrics, algo_name, solve_speed), grid, start, goal, solve_speed)
                    if result:
                        _, explored, time_taken, path_len = result
                        metrics = (explored, time_taken, path_len)
                        performance_history[algo_name] = metrics
                        play_sound("complete")
                    else:
                        message = "No path found!"

                # Algorithm Selection
                if event.key == pygame.K_1: algo_index = 0
                if event.key == pygame.K_2: algo_index = 1

                # Comparison View (Log to console)
                if event.key == pygame.K_c:
                    print("\n--- Algorithm Performance Comparison ---")
                    for name, data in performance_history.items():
                        print(f"{name: <5} | Explored: {data[0]: <5} | Time: {data[1]:.4f}s | Path: {data[2]}")
                    print("----------------------------------------")

                # Reset Grid
                if event.key == pygame.K_r:
                    start, goal, metrics = None, None, None
                    message = "Grid Reset"
                    grid = make_grid(ROWS, width)
                    performance_history = {}

                # Random Maze Generation
                if event.key == pygame.K_m:
                    generate_maze(grid, start, goal)
                    metrics, message = None, "Maze Generated"

                # Random Obstacles
                if event.key == pygame.K_o:
                    random_obstacles(grid, density=0.3, start_node=start, goal_node=goal)
                    metrics, message = None, "Obstacles Added"

                # Grid Size Switching
                if event.key == pygame.K_4:
                    ROWS = 10
                    start, goal, metrics, message = None, None, None, None
                    grid = make_grid(ROWS, width)
                    performance_history = {}
                elif event.key == pygame.K_5:
                    ROWS = 20
                    start, goal, metrics, message = None, None, None, None
                    grid = make_grid(ROWS, width)
                    performance_history = {}

                # Manual Player Movement (Arrow Keys)
                if start:
                    curr_r, curr_c = start.get_pos()
                    nr, nc = curr_r, curr_c
                    if event.key == pygame.K_UP: nr, nc = move_player(grid, (curr_r, curr_c), -1, 0)
                    elif event.key == pygame.K_DOWN: nr, nc = move_player(grid, (curr_r, curr_c), 1, 0)
                    elif event.key == pygame.K_LEFT: nr, nc = move_player(grid, (curr_r, curr_c), 0, -1)
                    elif event.key == pygame.K_RIGHT: nr, nc = move_player(grid, (curr_r, curr_c), 0, 1)
                    
                    if (nr, nc) != (curr_r, curr_c):
                        start.reset()
                        start = grid[nr][nc]
                        start.make_start()
                        if start == goal:
                            message = "Goal Reached! Press R to reset."
                            play_sound("complete")

    pygame.quit()

if __name__ == "__main__":
    main(WIN, WIDTH)
