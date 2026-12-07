def color_graph(graph, colors):
    assign = {}
    def ok(v, c):
        return all(assign.get(n) != c for n in graph[v])
    def solve(i, nodes):
        if i == len(nodes):
            return True
        v = nodes[i]
        for c in colors:
            if ok(v, c):
                assign[v] = c
                if solve(i + 1, nodes):
                    return True
                del assign[v]
        return False
    solve(0, list(graph))
    return assign

g = {'A': ['B','C'], 'B': ['A','C'], 'C': ['A','B','D'], 'D': ['C']}
print(color_graph(g, ['Red','Green','Blue']))