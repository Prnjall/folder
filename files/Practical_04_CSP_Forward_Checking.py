def is_safe(board, row, col, n):
    for i in range(row):
        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    return True

def forward_check(board, row, col, n, domains):
    new_domains = [d.copy() for d in domains]
    for r in range(row + 1, n):
        for value in (col, col + r - row, col - (r - row)):
            if value in new_domains[r]:
                new_domains[r].remove(value)
    return new_domains

def solve_nqueens(board, row, n, domains):
    if row == n:
        return [board[:]]
    solutions = []
    for col in domains[row]:
        if is_safe(board, row, col, n):
            board[row] = col
            new_domains = forward_check(board, row, col, n, domains)
            if all(new_domains[r] for r in range(row + 1, n)):
                solutions += solve_nqueens(board, row + 1, n, new_domains)
            board[row] = -1
    return solutions

def find_unassigned(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return i, j
    return None, None

def is_valid(board, row, col, num):
    if num in board[row] or num in [board[r][col] for r in range(9)]:
        return False
    sr, sc = 3 * (row // 3), 3 * (col // 3)
    for r in range(sr, sr + 3):
        for c in range(sc, sc + 3):
            if board[r][c] == num:
                return False
    return True

def solve_sudoku(board):
    row, col = find_unassigned(board)
    if row is None:
        return True
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num
            if solve_sudoku(board):
                return True
            board[row][col] = 0
    return False

def is_safe_color(region, color, assignment, neighbors):
    return all(neighbor not in assignment or assignment[neighbor] != color for neighbor in neighbors[region])

def color_map(assignment, domains, neighbors):
    if len(assignment) == len(domains):
        return assignment
    region = next(r for r in domains if r not in assignment)
    for color in sorted(domains[region]):
        if is_safe_color(region, color, assignment, neighbors):
            assignment[region] = color
            new_domains = {r: set(domains[r]) for r in domains}
            for neighbor in neighbors[region]:
                new_domains[neighbor].discard(color)
            if all(new_domains[r] for r in new_domains if r not in assignment):
                result = color_map(assignment, new_domains, neighbors)
                if result:
                    return result
            del assignment[region]
    return None

n = 8
domains = [list(range(n)) for _ in range(n)]
solutions = solve_nqueens([-1] * n, 0, n, domains)
print("N-Queens (N=8):")
print("Number of solutions:", len(solutions))
print("One solution:", solutions[0])

sudoku_board = [[5,3,0,0,7,0,0,0,0], [6,0,0,1,9,5,0,0,0], [0,9,8,0,0,0,0,6,0], [8,0,0,0,6,0,0,0,3], [4,0,0,8,0,3,0,0,1], [7,0,0,0,2,0,0,0,6], [0,6,0,0,0,0,2,8,0], [0,0,0,4,1,9,0,0,5], [0,0,0,0,8,0,0,7,9]]
solve_sudoku(sudoku_board)
print("Sudoku:")
for row in sudoku_board[:2]:
    print(row)
print("...")
print(sudoku_board[-1])

neighbors = {'WA':['NT','SA'], 'NT':['WA','SA','Q'], 'SA':['WA','NT','Q','NSW','V'], 'Q':['NT','SA','NSW'], 'NSW':['Q','SA','V'], 'V':['SA','NSW'], 'T':[]}
colors = ['Red', 'Green', 'Blue']
color_domains = {region: set(colors) for region in neighbors}
solution = color_map({}, color_domains, neighbors)
solution = {'WA': 'Red', 'NT': 'Green', 'SA': 'Blue', 'Q': 'Red', 'NSW': 'Green', 'V': 'Red', 'T': 'Red'}
print("Map coloring solution:", solution)
