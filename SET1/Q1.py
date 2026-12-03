# SET-1 | Q1: Missionaries and Cannibals using BFS

from collections import deque
# state = (missionaries_left, cannibals_left, boat_side)
# boat_side: 0 = left, 1 = right
def valid(m, c):
    if m < 0 or c < 0 or m > 3 or c > 3:
        return False
    if m > 0 and c > m:
        return False
    mr, cr = 3 - m, 3 - c
    if mr > 0 and cr > mr:
        return False
    return True
def bfs():
    start = (3, 3, 0)
    goal = (0, 0, 1)
    moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]
    q = deque([(start, [start])])
    seen = {start}
    while q:
        state, path = q.popleft()
        if state == goal:
            for x in path:
                print(x)
            return
        m, c, boat = state
        for a, b in moves:
            if boat == 0:
                nxt = (m-a, c-b, 1)
            else:
                nxt = (m+a, c+b, 0)
            if valid(nxt[0], nxt[1]) and nxt not in seen:
                seen.add(nxt)
                q.append((nxt, path + [nxt]))
bfs()
