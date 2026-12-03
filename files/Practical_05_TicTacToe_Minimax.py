import math

def print_board(board):
    for row in [board[i * 3:(i + 1) * 3] for i in range(3)]:
        print("| " + " | ".join(row) + " |")
    print()

def check_winner(board):
    combos = [[0,1,2], [3,4,5], [6,7,8], [0,3,6], [1,4,7], [2,5,8], [0,4,8], [2,4,6]]
    for combo in combos:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] != " ":
            return board[combo[0]]
    if " " not in board:
        return "Draw"
    return None

def minimax(board, depth, is_maximizing):
    winner = check_winner(board)
    if winner == "X":
        return -1
    if winner == "O":
        return 1
    if winner == "Draw":
        return 0
    if is_maximizing:
        best = -math.inf
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, depth + 1, False)
                board[i] = " "
                best = max(best, score)
        return best
    best = math.inf
    for i in range(9):
        if board[i] == " ":
            board[i] = "X"
            score = minimax(board, depth + 1, True)
            board[i] = " "
            best = min(best, score)
    return best

def best_move(board):
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    return move

def play_game():
    board = [" "] * 9
    print("You are X. Computer is O.")
    print_board(board)
    while True:
        try:
            move = int(input("Enter your move (0-8): "))
            if move < 0 or move > 8 or board[move] != " ":
                print("Invalid move. Try again.")
                continue
        except (ValueError, EOFError):
            print("Invalid move. Try again.")
            continue
        board[move] = "X"
        print_board(board)
        if check_winner(board):
            break
        ai_move = best_move(board)
        board[ai_move] = "O"
        print("Computer places O at position", ai_move)
        print_board(board)
        if check_winner(board):
            break
    winner = check_winner(board)
    if winner == "Draw":
        print("It's a Draw!")
    else:
        print("Winner is:", winner)

play_game()
