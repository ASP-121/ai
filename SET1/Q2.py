# SET-1 | Q2: BFS – path from start node to goal node

from collections import deque
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}
def bfs(start, goal):
    q = deque([[start]])
    seen = {start}
    while q:
        path = q.popleft()
        node = path[-1]
        if node == goal:
            print("Path:", path)
            print("Depth:", len(path) - 1)
            return
        for nxt in graph[node]:
            if nxt not in seen:
                seen.add(nxt)
                q.append(path + [nxt])
    print("Goal not found")
s = input("Start node: ").upper()
g = input("Goal node: ").upper()
bfs(s, g)
