# The root maximizes and its three children minimize.
tree = [[6, 5, 7], [2, 9, 8], [4, 7, 5]]
inf = float("inf")


def search(node, maximizing, alpha, beta, prune):
    if isinstance(node, int):
        return node, 1  # Utility and number of leaves examined
    best = -inf if maximizing else inf
    visited = 0
    for child in node:
        value, count = search(child, not maximizing, alpha, beta, prune)
        visited += count
        if maximizing:
            best = max(best, value)
            alpha = max(alpha, best)
        else:
            best = min(best, value)
            beta = min(beta, best)
        if prune and alpha >= beta:
            break
    return best, visited


plain, n = search(tree, True, -inf, inf, False)
pruned, m = search(tree, True, -inf, inf, True)
print(f"Minimax      value = {plain}, leaves = {n}")
print(f"Alpha-beta   value = {pruned}, leaves = {m}")
print(f"Leaves skipped = {n-m} of {n} ({(n-m)/n:.1%})")
