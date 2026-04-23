def dfs(graph, start, end):
    stack = [(start, [start], 0)]
    visited = set()

    while stack:
        node, path, dist = stack.pop()

        if node == end:
            return path, dist

        if node not in visited:
            visited.add(node)

            for neighbor in graph.get(node, {}):
                d = graph[node][neighbor]["distance"]
                stack.append((neighbor, path + [neighbor], dist + d))

    return [], 0