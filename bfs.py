from collections import deque

def bfs(graph, start, end):
    visited = set()
    queue = deque([(start, [start], 0)])

    while queue:
        node, path, dist = queue.popleft()

        if node == end:
            return path, dist

        if node not in visited:
            visited.add(node)

            for neighbor in graph.get(node, {}):
                d = graph[node][neighbor]["distance"]
                queue.append((neighbor, path + [neighbor], dist + d))

    return [], 0