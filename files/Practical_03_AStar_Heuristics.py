
import math
from heapq import heappush, heappop

def manhattan(a,b):
    return abs(a[0]-b[0])+abs(a[1]-b[1])

def euclidean(a,b):
    return math.sqrt((a[0]-b[0])**2+(a[1]-b[1])**2)

def astar(grid,start,goal,h):
    q=[(h(start,goal),0,start,[start])]
    visited=set()
    while q:
        f,g,cur,path=heappop(q)
        if cur==goal: return path,g
        if cur in visited: continue
        visited.add(cur)
        for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
            x,y=cur[0]+dx,cur[1]+dy
            if 0<=x<len(grid) and 0<=y<len(grid[0]) and grid[x][y]==0 and (x,y) not in visited:
                ng=g+1
                heappush(q,(ng+h((x,y),goal),ng,(x,y),path+[(x,y)]))
    return None,None

grid=[[0,0,0,0,1],[1,1,0,1,0],[0,0,0,0,0],[0,1,1,1,0],[0,0,0,0,0]]
start=(0,0)
goal=(4,4)

for h,n in [(manhattan,"Manhattan"),(euclidean,"Euclidean")]:
    path,cost=astar(grid,start,goal,h)
    print("\nUsing",n,"Heuristic")
    print("Path:",path)
    print("Number of Moves:",cost)
