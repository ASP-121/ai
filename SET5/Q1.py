# SET-5 | Q1: IDDFS – depth and path

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}
def dfs(node, goal, limit, path):
    if node == goal:
        return path
    if limit == 0:
        return None
    for nxt in graph[node]:
        if nxt not in path:
            ans = dfs(nxt, goal, limit - 1, path + [nxt])
            if ans:
                return ans
    return None
def iddfs(start, goal):
    for depth in range(10):
        ans = dfs(start, goal, depth, [start])
        if ans:
            print("Path:", ans)
            print("Depth:", len(ans) - 1)
            return
    print("Goal not found")
iddfs(input("Start: ").upper(), input("Goal: ").upper())
