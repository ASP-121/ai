# SET-4 | Q2: 8-Puzzle – optimal moves using A*

import heapq
start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)
def heuristic(state):
    count = 0
    for i in range(9):
        if state[i] != 0 and state[i] != goal[i]:
            count += 1
    return count
def neighbors(state):
    zero = state.index(0)
    r, c = zero // 3, zero % 3
    result = []
    for dr, dc, move in [(-1,0,"Up"), (1,0,"Down"), (0,-1,"Left"), (0,1,"Right")]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            j = nr * 3 + nc
            temp = list(state)
            temp[zero], temp[j] = temp[j], temp[zero]
            result.append((tuple(temp), move))
    return result
pq = [(heuristic(start), 0, start, [])]
best = {start: 0}
while pq:
    f, cost, state, path = heapq.heappop(pq)
    if state == goal:
        print("Moves:", len(path))
        print("Sequence:", path)
        for i in range(0, 9, 3):
            print(state[i:i+3])

        break
    if cost != best[state]:
        continue
    for nxt, move in neighbors(state):
        new_cost = cost + 1
        if nxt not in best or new_cost < best[nxt]:
            best[nxt] = new_cost
            heapq.heappush(pq, (new_cost + heuristic(nxt), new_cost, nxt, path + [move]))
else:
    print("No solution")
