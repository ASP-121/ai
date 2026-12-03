# SET-3 | Q2: 8-Queens using Backtracking

board = [-1] * 8
def safe(row, col):
    for r in range(row):
        c = board[r]
        if c == col or abs(c - col) == abs(r - row):
            return False
    return True
def solve(row):
    if row == 8:
        return True
    for col in range(8):
        if safe(row, col):
            board[row] = col
            if solve(row + 1):
                return True
            board[row] = -1
    return False
if solve(0):
    for r in range(8):
        print(" ".join("Q" if board[r] == c else "." for c in range(8)))
else:
    print("No solution")
