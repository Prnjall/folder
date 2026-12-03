
from collections import deque

moves = {'U': -3, 'D': 3, 'L': -1, 'R': 1}

def is_valid(p, m):
    return not (m == 'L' and p % 3 == 0 or
                m == 'R' and p % 3 == 2 or
                m == 'U' and p < 3 or
                m == 'D' and p > 5)

def get_neighbors(s):
    p = s.index('0')
    result = []
    for m, step in moves.items():
        if is_valid(p, m):
            a = list(s)
            q = p + step
            a[p], a[q] = a[q], a[p]
            result.append(''.join(a))
    return result

def bfs(start, goal):
    visited, queue, order = {start}, deque([start]), []
    while queue:
        s = queue.popleft()
        order.append(s)
        if s == goal:
            break
        for n in get_neighbors(s):
            if n not in visited:
                visited.add(n)
                queue.append(n)
    return order

def dfs(start, goal):
    visited, stack, order = {start}, [start], []
    while stack:
        s = stack.pop()
        order.append(s)
        if s == goal:
            break
        for n in get_neighbors(s):
            if n not in visited:
                visited.add(n)
                stack.append(n)
    return order

start = "123450678"
goal = "123456780"

for name, search in [("BFS", bfs), ("DFS", dfs)]:
    order = search(start, goal)
    print(name, "for 8-Puzzle (Partial)")
    print(*order[:2], "...", order[-1], sep="\n")
    print("Goal reached!" if order[-1] == goal else "Goal not reachable!")
