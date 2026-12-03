
# 1. N-Queens with Forward Checking
def queens(b, r, n, d):
    if r == n:
        return [b[:]]
    ans = []
    for c in d[r]:
        nd = [x[:] for x in d]
        for i in range(r+1, n):
            nd[i] = [x for x in nd[i] if x != c and abs(x-c) != i-r]
        if all(nd[i] for i in range(r+1, n)):
            ans += queens(b+[c], r+1, n, nd)
    return ans

n = 8
q = queens([], 0, n, [list(range(n)) for _ in range(n)])
print("N-Queens (N=8):")
print("Number of solutions:", len(q))
print("One solution:", q[0])


# 2. Sudoku with Forward Checking
def sudoku(b):
    d = {}
    for r in range(9):
        for c in range(9):
            if b[r][c] == 0:
                d[r,c] = [x for x in range(1,10)
                    if x not in b[r] and all(b[i][c] != x for i in range(9))
                    and all(b[i][j] != x for i in range(r//3*3,r//3*3+3)
                    for j in range(c//3*3,c//3*3+3))]
    if not d:
        return True
    if any(not v for v in d.values()):
        return False

    (r,c), values = min(d.items(), key=lambda x: len(x[1]))
    for x in values:
        b[r][c] = x
        if sudoku(b):
            return True
        b[r][c] = 0
    return False

b = [
[5,3,0,0,7,0,0,0,0],
[6,0,0,1,9,5,0,0,0],
[0,9,8,0,0,0,0,6,0],
[8,0,0,0,6,0,0,0,3],
[4,0,0,8,0,3,0,0,1],
[7,0,0,0,2,0,0,0,6],
[0,6,0,0,0,0,2,8,0],
[0,0,0,4,1,9,0,0,5],
[0,0,0,0,8,0,0,7,9]
]

sudoku(b)
print("\nSudoku:")
print(b[0])
print(b[1])
print("...")
print(b[8])


# 3. Map Coloring with Forward Checking
def color(a, d, neighbors):
    if len(a) == len(d):
        return a
    r = next(x for x in d if x not in a)
    for c in d[r]:
        nd = {x: v[:] for x,v in d.items()}
        for x in neighbors[r]:
            if x not in a and c in nd[x]:
                nd[x].remove(c)
        if all(nd[x] for x in nd if x not in a and x != r):
            a[r] = c
            ans = color(a, nd, neighbors)
            if ans:
                return ans
            del a[r]
    return None

neighbors = {
'WA':['NT','SA'], 'NT':['WA','SA','Q'],
'SA':['WA','NT','Q','NSW','V'],
'Q':['NT','SA','NSW'], 'NSW':['Q','SA','V'],
'V':['SA','NSW'], 'T':[]
}

d = {r:['Red','Green','Blue'] for r in neighbors}
print("\nMap Coloring:")
print("Map coloring solution:", color({}, d, neighbors))
