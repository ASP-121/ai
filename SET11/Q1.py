# SET-11 | Q1: DFS – Path from Start Node to Goal Node

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}
def dfs(node, goal, path):
    if node == goal:
        return path
    for nxt in graph[node]:
        if nxt not in path:

            ans = dfs(nxt, goal, path + [nxt])
            if ans:
                return ans
    return None
start = input("Start node: ").upper()
goal = input("Goal node: ").upper()
if start not in graph or goal not in graph:
    print("Node not present in graph")
else:
    ans = dfs(start, goal, [start])
    if ans:
        print("Path:", ans)
        print("Depth:", len(ans) - 1)
    else:
        print("Goal not found")
