import heapq

def heuristic(a, b):
    return 1

def astar(graph, start, end):
    pq = [(0, start, [start], 0)]
    visited = set()

    while pq:
        _, node, path, dist = heapq.heappop(pq)

        if node == end:
            return path, dist

        if node in visited:
            continue

        visited.add(node)

        for neighbor in graph.get(node, {}):
            d = graph[node][neighbor]["distance"]
            new_dist = dist + d
            priority = new_dist + heuristic(neighbor, end)

            heapq.heappush(pq, (priority, neighbor, path + [neighbor], new_dist))

    return [], 0