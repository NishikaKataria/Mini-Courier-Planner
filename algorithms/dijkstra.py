def build_graph(edges):
    graph = {}

    for u, v, weight in edges:
        if u not in graph:
            graph[u] = []

        if v not in graph:
            graph[v] = []

        graph[u].append((v, weight))
        graph[v].append((u, weight))

    return graph


def dijkstra(graph, source):
    distances = {node: float("inf") for node in graph}
    parents = {node: None for node in graph}

    distances[source] = 0
    visited = set()

    while len(visited) < len(graph):
        current = None

        for node in sorted(graph):
            if node not in visited:
                if current is None or distances[node] < distances[current]:
                    current = node

        if current is None or distances[current] == float("inf"):
            break

        visited.add(current)

        for neighbor, weight in graph[current]:
            new_distance = distances[current] + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                parents[neighbor] = current

    return distances, parents


def get_path(parents, destination):
    path = []

    while destination is not None:
        path.append(destination)
        destination = parents[destination]

    path.reverse()

    return path