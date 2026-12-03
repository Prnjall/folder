import math
from heapq import heappush, heappop

def manhattan(current, goal):
    return abs(current[0] - goal[0]) + abs(current[1] - goal[1])

def euclidean(current, goal):
    return math.sqrt((current[0] - goal[0]) ** 2 + (current[1] - goal[1]) ** 2)

def astar(grid, start, goal, heuristic):
    rows, cols = len(grid), len(grid[0])
    open_list = []
    heappush(open_list, (heuristic(start, goal), 0, start, [start]))
    visited = set()
    while open_list:
        f, g, current, path = heappop(open_list)
        if current == goal:
            return path, g
        if current in visited:
            continue
        visited.add(current)
        x, y = current
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0 and (nx, ny) not in visited:
                new_g = g + 1
                new_f = new_g + heuristic((nx, ny), goal)
                heappush(open_list, (new_f, new_g, (nx, ny), path + [(nx, ny)]))
    return None, None

grid = [[0,0,0,0,1], [1,1,0,1,0], [0,0,0,0,0], [0,1,1,1,0], [0,0,0,0,0]]
start = (0, 0)
goal = (4, 4)
path, cost = astar(grid, start, goal, manhattan)
print("Using Manhattan Heuristic")
print("Path :", path)
print("Number of Moves :", cost)
print()
path, cost = astar(grid, start, goal, euclidean)
print("Using Euclidean Heuristic")
print("Path :", path)
print("Number of Moves :", cost)
