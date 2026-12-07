def dls(node, goal, tree, limit):
    if node == goal: return [node]
    if limit == 0: return None
    for child in tree.get(node, []):
        p = dls(child, goal, tree, limit - 1)
        if p: return [node] + p
    return None

def iddfs(start, goal, tree, max_depth=10):
    for d in range(max_depth + 1):
        p = dls(start, goal, tree, d)
        if p: return p

tree = {'S': ['A','B'], 'A': ['C','D'], 'B': ['E']}
print(iddfs('S', 'E', tree))   # ['S', 'B', 'E']