import heapq

graph = {
    'S': [('A', 1), ('B', 4)],
    'A': [('C', 3), ('D', 5)],
    'B': [('D', 2)],
    'C': [('G', 5)],
    'D': [('G', 3)],
    'G': []
}
h = {'S': 7, 'A': 6, 'B': 2, 'C': 4, 'D': 3, 'G': 0}

def a_star(start, goal):
    # Priority queue ordered by f(n) = g(n) + h(n)
    frontier = [(h[start], 0, start, [start])]
    best_g = {start: 0}
    while frontier:
        f, g, node, path = heapq.heappop(frontier)
        if node == goal:
            return path, g
        for nxt, w in graph[node]:
            new_g = g + w
          
            if nxt not in best_g or new_g < best_g[nxt]:
                best_g[nxt] = new_g
                heapq.heappush(frontier, (new_g + h[nxt], new_g, nxt, path + [nxt]))
    return None, float('inf')

path, cost = a_star('S', 'G')
print(path, cost)   