# SET-2 | Q1: Alpha-Beta Pruning

tree = [[3, 5], [6, 9], [1, 2], [0, -1]]

def alphabeta(node, depth, alpha, beta, is_max):
    if depth == 2:
        return node
    if is_max:
        best = -999
        for child in node:
            value = alphabeta(child, depth + 1, alpha, beta, False)
            best = max(best, value)
            alpha = max(alpha, best)
            if alpha >= beta:
                break
        return best
    else:
        best = 999
        for child in node:
            value = alphabeta(child, depth + 1, alpha, beta, True)
            best = min(best, value)
            beta = min(beta, best)
            if alpha >= beta:
                break
        return best

best = alphabeta(tree, 0, -999, 999, True)
values = [min(branch) for branch in tree]
move = values.index(max(values)) + 1
print("Best value:", best)
print("Best move: Child", move)
