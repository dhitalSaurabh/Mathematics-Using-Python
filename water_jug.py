from collections import deque

def water_jug(cap_x, cap_y, goal):
    start = (0, 0)
    queue = deque([(start, [start])])
    visited = {start}
    while queue:
        (x, y), path = queue.popleft()
        if x == goal:
            return path
        pour_xy = min(x, cap_y - y)   
        pour_yx = min(y, cap_x - x)   
        moves = [
            (cap_x, y),                    # fill jug X
            (x, cap_y),                    # fill jug Y
            (0, y),                        # empty jug X
            (x, 0),                        # empty jug Y
            (x - pour_xy, y + pour_xy),    # pour X into Y
            (x + pour_yx, y - pour_yx),    # pour Y into X
        ]
        for state in moves:
            if state not in visited:
                visited.add(state)
                queue.append((state, path + [state]))
    return None

print(water_jug(4, 3, 2))
