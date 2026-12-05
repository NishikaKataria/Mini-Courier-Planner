from algorithms.dijkstra import dijkstra, get_path


def nearest_neighbor_tsp(graph, depot, destinations):
    unvisited = set(destinations)
    unvisited.discard(depot)

    current = depot
    route = [depot]
    full_path = [depot]
    total_distance = 0

    while unvisited:
        distances, parents = dijkstra(graph, current)

        nearest = min(
            unvisited,
            key=lambda node: (distances[node], node)
        )

        if distances[nearest] == float("inf"):
            raise ValueError("Destination is unreachable")

        total_distance += distances[nearest]

        path = get_path(parents, nearest)
        full_path.extend(path[1:])

        route.append(nearest)
        unvisited.remove(nearest)

        current = nearest

    # Return to warehouse

    distances, parents = dijkstra(graph, current)

    total_distance += distances[depot]

    path = get_path(parents, depot)
    full_path.extend(path[1:])

    route.append(depot)

    return route, full_path, total_distance