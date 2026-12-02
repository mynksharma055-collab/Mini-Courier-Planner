
import heapq


def dijkstra(graph, start):
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}

    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(
            priority_queue
        )

        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node

                heapq.heappush(
                    priority_queue,
                    (distance, neighbor)
                )

    return distances, previous


def get_path(previous, start, destination):
    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    if not path or path[0] != start:
        return []

    return path



def nearest_neighbor(graph, start):
    unvisited = set(graph.keys())
    unvisited.remove(start)

    route = [start]
    total_distance = 0
    current = start

    while unvisited:
        distances, previous = dijkstra(graph, current)

        reachable = [
            node for node in unvisited
            if distances[node] != float("inf")
        ]

        if not reachable:
            break

        next_node = min(
            reachable,
            key=lambda node: distances[node]
        )

        leg = get_path(previous, current, next_node)

        if not leg:
            break

        total_distance += distances[next_node]
        route.extend(leg[1:])

        for node in leg:
            unvisited.discard(node)

        current = next_node

    distances, previous = dijkstra(graph, current)
    return_path = get_path(previous, current, start)

    if return_path:
        total_distance += distances[start]
        route.extend(return_path[1:])

    return route, total_distance
