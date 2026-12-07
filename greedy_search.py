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

def greedy_best_first(start, goal):

    frontier = [(h[start], start, [start], 0)]
    visited = set()
    while frontier:
        _, node, path, cost = heapq.heappop(frontier)
        if node == goal:
            return path, cost
        if node in visited:
            continue
        visited.add(node)
        for nxt, w in graph[node]:
            if nxt not in visited:
                heapq.heappush(frontier, (h[nxt], nxt, path + [nxt], cost + w))
    return None, float('inf')

path, cost = greedy_best_first('S', 'G')
print(path, cost)   