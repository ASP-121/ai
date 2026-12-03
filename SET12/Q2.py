# SET-12 | Q2: BFS – 8-Puzzle path and moves

from collections import deque
start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
def get_next(state):
    z = state.index(0)
    r, c = z // 3, z % 3
    ans = []
    for dr, dc, name in [(-1,0,"Up"), (1,0,"Down"), (0,-1,"Left"), (0,1,"Right")]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            temp = list(state)
            temp[z], temp[j] = temp[j], temp[z]
            ans.append((tuple(temp), name))
    return ans
q = deque([(start, [], [start])])
seen = {start}
while q:
    state, moves, path = q.popleft()
    if state == goal:
        print("Number of moves:", len(moves))
        print("Moves:", moves)
        print("Path:")
        for s in path:
            print(s[0:3], s[3:6], s[6:9])
        break
    for nxt, move in get_next(state):
        if nxt not in seen:
            seen.add(nxt)
            q.append((nxt, moves + [move], path + [nxt]))
else:
    print("No solution")
