
from collections import deque

def jug(m, n, d):
    q, v = deque([((0,0), [])]), set()
    while q:
        (x,y), p = q.popleft()
        if (x,y) in v: continue
        v.add((x,y))
        if d in (x,y):
            print("Initial State: (0, 0)")
            for a,s in p: print(a+":",s)
            print("Goal reached:",(x,y))
            return
        a,b = min(x,n-y), min(y,m-x)
        moves = [("Fill Jug1",(m,y)), ("Fill Jug2",(x,n)),
                 ("Empty Jug1",(0,y)), ("Empty Jug2",(x,0)),
                 ("Pour Jug1 → Jug2",(x-a,y+a)),
                 ("Pour Jug2 → Jug1",(x+b,y-b))]
        for op,s in moves:
            if s not in v: q.append((s,p+[(op,s)]))
    print("Solution does not exist!")

jug(int(input("Jug1: ")), int(input("Jug2: ")), int(input("Target: ")))