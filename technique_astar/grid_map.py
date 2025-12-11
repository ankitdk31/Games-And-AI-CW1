# technique_astar/grid_map.py
import random

class GridMap:
    def __init__(self, cols, rows, obstacle_prob=0.18):
        self.cols = cols
        self.rows = rows
        # 0 = free, 1 = obstacle
        self.grid = [[0 for _ in range(rows)] for _ in range(cols)]
        for x in range(cols):
            for y in range(rows):
                if random.random() < obstacle_prob:
                    self.grid[x][y] = 1

    def in_bounds(self, node):
        x,y = node
        return 0 <= x < self.cols and 0 <= y < self.rows

    def passable(self, node):
        x,y = node
        return self.grid[x][y] == 0

    def neighbors(self, node, allow_diagonal=False):
        x,y = node
        dirs = [(1,0),(-1,0),(0,1),(0,-1)]
        if allow_diagonal:
            dirs += [(1,1),(1,-1),(-1,1),(-1,-1)]
        result = []
        for dx,dy in dirs:
            n = (x+dx, y+dy)
            if self.in_bounds(n) and self.passable(n):
                result.append(n)
        return result
