def alphabeta(node, depth, a, b, maxing):
    if isinstance(node, int):
        return node
    if maxing:
        v = float('-inf')
        for c in node:
            v = max(v, alphabeta(c, depth + 1, a, b, False))
            a = max(a, v)
            if a >= b: break
        return v
    v = float('inf')
    for c in node:
        v = min(v, alphabeta(c, depth + 1, a, b, True))
        b = min(b, v)
        if a >= b: break
    return v

print(alphabeta([[3, 5], [2, 9]], 0, float('-inf'), float('inf'), True))  # 3