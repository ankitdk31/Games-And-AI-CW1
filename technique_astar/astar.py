# technique_astar/astar.py
from queue import PriorityQueue
import math

def heuristic(a, b):
    # Manhattan distance (grid)
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def reconstruct_path(came_from, current):
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    path.reverse()
    return path

def a_star(start, goal, grid_map, allow_diagonal=False):
    if not grid_map.passable(start) or not grid_map.passable(goal):
        return None, set()
    open_set = PriorityQueue()
    open_set.put((0, start))
    came_from = {}
    g_score = {start: 0}
    f_score = {start: heuristic(start, goal)}
    closed = set()

    while not open_set.empty():
        _, current = open_set.get()
        if current == goal:
            return reconstruct_path(came_from, current), closed
        closed.add(current)
        for neighbor in grid_map.neighbors(current, allow_diagonal):
            tentative_g = g_score[current] + 1  # cost 1 per move
            if tentative_g < g_score.get(neighbor, float('inf')):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f = tentative_g + heuristic(neighbor, goal)
                f_score[neighbor] = f
                open_set.put((f, neighbor))
    return None, closed
