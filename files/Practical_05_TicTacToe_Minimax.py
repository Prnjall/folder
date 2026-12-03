
import math

def print_board(b):
    for i in range(0, 9, 3):
        print("| " + " | ".join(b[i:i+3]) + " |")
    print()

def check_winner(b):
    wins = [(0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,c,d in wins:
        if b[a] == b[c] == b[d] != " ":
            return b[a]
    return "Draw" if " " not in b else None

def minimax(b, is_max):
    w = check_winner(b)
    if w == "O": return 1
    if w == "X": return -1
    if w == "Draw": return 0

    best = -math.inf if is_max else math.inf
    for i in range(9):
        if b[i] == " ":
            b[i] = "O" if is_max else "X"
            score = minimax(b, not is_max)
            b[i] = " "
            best = max(best, score) if is_max else min(best, score)
    return best

def best_move(b):
    best, move = -math.inf, None
    for i in range(9):
        if b[i] == " ":
            b[i] = "O"
            score = minimax(b, False)
            b[i] = " "
            if score > best:
                best, move = score, i
    return move

def play_game():
    b = [" "] * 9
    print("You are X. Computer is O.")
    print_board(b)

    while True:
        try:
            move = int(input("Enter your move (0-8): "))
            if move not in range(9) or b[move] != " ":
                print("Invalid move!")
                continue
        except ValueError:
            print("Invalid move!")
            continue

        b[move] = "X"
        print_board(b)
        if check_winner(b): break

        move = best_move(b)
        b[move] = "O"
        print("Computer places O at position", move)
        print_board(b)
        if check_winner(b): break

    w = check_winner(b)
    print("It's a Draw!" if w == "Draw" else "Winner is:", w)

play_game()
