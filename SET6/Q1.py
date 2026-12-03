# SET-6 | Q1: Water Jug Problem – 4 litre and 3 litre jugs

from collections import deque
def solve():
    start = (0, 0)
    q = deque([(start, [start])])
    seen = {start}
    while q:

        (a, b), path = q.popleft()
        if a == 2:
            print("Steps:")
            for state in path:
                print(state)
            return
        # Fill either jug, empty either jug, or pour one jug into the other
        next_states = [
            (4, b), (a, 3), (0, b), (a, 0),
            (a - min(a, 3-b), b + min(a, 3-b)),
            (a + min(b, 4-a), b - min(b, 4-a))
        ]
        for nxt in next_states:
            if nxt not in seen:
                seen.add(nxt)
                q.append((nxt, path + [nxt]))
solve()
