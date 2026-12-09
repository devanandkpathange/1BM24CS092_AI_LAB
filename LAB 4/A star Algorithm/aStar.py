
import heapq

graph = {
    'A': [('B', 1), ('C', 3), ('H', 7)],
    'B': [('D', 4), ('E', 6)],
    'C': [('F', 3), ('G', 2)],
    'D': [('E', 1)],
    'E': [],
    'F': [('H', 1)],
    'G': [('H', 2)],
    'H': []
}

heuristic = {
    'A': 5,
    'B': 3,
    'C': 4,
    'D': 2,
    'E': 6,
    'F': 3,
    'G': 1,
    'H': 0
}

def astar(start, goal):
    open_list = []

    heapq.heappush(
        open_list,
        (heuristic[start], 0, start, [start])
    )

    closed = {}

    while open_list:
        f, g, node, path = heapq.heappop(open_list)

        if node == goal:
            return path, g

        if node in closed and closed[node] <= g:
            continue

        closed[node] = g

        for neighbor, cost in graph[node]:
            new_g = g + cost
            new_f = new_g + heuristic[neighbor]

            if neighbor not in closed or new_g < closed[neighbor]:
                heapq.heappush(
                    open_list,
                    (
                        new_f,
                        new_g,
                        neighbor,
                        path + [neighbor]
                    )
                )

    return None, None


path, cost = astar('A', 'H')

if path:
    print("Path:", " -> ".join(path))
    print("Total Cost:", cost)
else:
    print("No path found")
