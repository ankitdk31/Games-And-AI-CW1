# technique_astar/astar_demo.py
import pygame, sys
from grid_map import GridMap
from astar import a_star
pygame.init()

CELL = 20
COLS = 36
ROWS = 26
W, H = COLS*CELL, ROWS*CELL
screen = pygame.display.set_mode((W, H))
clock = pygame.time.Clock()
FONT = pygame.font.SysFont("consolas", 16)

grid = GridMap(COLS, ROWS, obstacle_prob=0.18)
start = (1, 1)
goal = (COLS-2, ROWS-2)
path, closed = a_star(start, goal, grid)

show_explored = True

def draw():
    screen.fill((10,10,10))
    for x in range(COLS):
        for y in range(ROWS):
            rect = pygame.Rect(x*CELL, y*CELL, CELL, CELL)
            if grid.grid[x][y] == 1:
                pygame.draw.rect(screen, (70,70,70), rect)
            else:
                pygame.draw.rect(screen, (28,28,28), rect)
            pygame.draw.rect(screen, (20,20,20), rect, 1)
    # closed/explored nodes
    if show_explored and closed:
        for (x,y) in closed:
            pygame.draw.rect(screen, (60,60,120), (x*CELL, y*CELL, CELL, CELL))
    # path
    if path:
        for (x,y) in path:
            pygame.draw.rect(screen, (80,200,80), (x*CELL+4, y*CELL+4, CELL-8, CELL-8))
    # start/goal
    pygame.draw.rect(screen, (50,200,50), (start[0]*CELL+3, start[1]*CELL+3, CELL-6, CELL-6))
    pygame.draw.rect(screen, (200,50,50), (goal[0]*CELL+3, goal[1]*CELL+3, CELL-6, CELL-6))

    info = [
        "A* Demo - Click to set GOAL. Right click to set START. Press R to regenerate obstacles.",
        f"Path length: {len(path) if path else 'N/A'}"
    ]
    for i, t in enumerate(info):
        screen.blit(FONT.render(t, True, (230,230,230)), (8, 8 + i*18))

def index_from_mouse(pos):
    mx,my = pos
    return mx//CELL, my//CELL

def compute_path():
    global path, closed
    path, closed = a_star(start, goal, grid)

def main():
    global start, goal, grid, path, closed, show_explored
    compute_path()
    while True:
        for ev in pygame.event.get():
            if ev.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if ev.type == pygame.MOUSEBUTTONDOWN:
                if ev.button == 1:  # left -> set goal
                    goal = index_from_mouse(ev.pos)
                    compute_path()
                elif ev.button == 3:  # right -> set start
                    start = index_from_mouse(ev.pos)
                    compute_path()
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_r:
                    grid = GridMap(COLS, ROWS, obstacle_prob=0.18)
                    compute_path()
                if ev.key == pygame.K_e:
                    show_explored = not show_explored

        draw()
        pygame.display.flip()
        clock.tick(30)

if __name__ == "__main__":
    main()
