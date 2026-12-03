# SET-10 | Q1: Tic-Tac-Toe using Minimax (Human vs AI)

board = [" "] * 9
def show():
    print()
    for i in range(0, 9, 3):
        print(board[i], "|", board[i+1], "|", board[i+2])
        if i < 6:
            print("--+---+--")
    print("Positions: 1 to 9")
def winner(p):
    lines = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    for a, b, c in lines:
        if board[a] == board[b] == board[c] == p:
            return True
    return False
def minimax(ai_turn):
    if winner("O"):
        return 1
    if winner("X"):
        return -1
    if " " not in board:
        return 0
    if ai_turn:
        best = -2
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                best = max(best, minimax(False))
                board[i] = " "
        return best
    else:
        best = 2
        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                best = min(best, minimax(True))
                board[i] = " "
        return best
def ai_move():
    best_score = -2
    move = -1
    for i in range(9):

        if board[i] == " ":
            board[i] = "O"
            score = minimax(False)
            board[i] = " "
            if score > best_score:
                best_score = score
                move = i
    if move != -1:
        board[move] = "O"
while True:
    show()
    pos = int(input("Choose position (1-9): ")) - 1
    if pos < 0 or pos > 8 or board[pos] != " ":
        print("Invalid position")
        continue
    board[pos] = "X"
    if winner("X"):
        show()
        print("You win!")
        break
    if " " not in board:
        show()
        print("Draw!")
        break
    ai_move()
    if winner("O"):
        show()
        print("AI wins!")
        break
    if " " not in board:
        show()
        print("Draw!")
        break
