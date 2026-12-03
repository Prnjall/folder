from collections import deque

moves = {'U': -3, 'D': 3, 'L': -1, 'R': 1}

def is_valid(pos, move):
    if move == 'L' and pos % 3 == 0:
        return False
    if move == 'R' and pos % 3 == 2:
        return False
    if move == 'U' and pos < 3:
        return False
    if move == 'D' and pos > 5:
        return False
    return True

def get_neighbors(state):
    neighbors = []
    zero_pos = state.index('0')
    for move, step in moves.items():
        if is_valid(zero_pos, move):
            new_state = list(state)
            swap_pos = zero_pos + step
            new_state[zero_pos], new_state[swap_pos] = new_state[swap_pos], new_state[zero_pos]
            neighbors.append(''.join(new_state))
    return neighbors

def bfs(start, goal):
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        state = queue.popleft()
        order.append(state)
        if state == goal:
            return order
        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order

def dfs(start, goal):
    visited = {start}
    stack = [start]
    order = []
    while stack:
        state = stack.pop()
        order.append(state)
        if state == goal:
            return order
        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)
    return order

start = "123405678"
goal = "123456780"
print("BFS for 8-Puzzle (Partial)")
bfs_order = bfs(start, goal)
print(bfs_order[0])
print(bfs_order[1])
print("...")
print(bfs_order[-1])
print("Goal reached!")
print("DFS for 8-Puzzle (Partial)")
dfs_order = dfs(start, goal)
print(dfs_order[0])
print("...")
print(dfs_order[-1])
print("Goal reached!")
