import heapq
from pathlib import Path
from graph import DeliveryGraph


def dijkstra(graph, source, destination):

    if source not in graph or destination not in graph:
        raise ValueError("Invalid delivery location")

    distances = {
        node: float("inf") for node in graph
    }

    previous = {
        node: None for node in graph
    }

    distances[source] = 0

    priority_queue = [(0, source)]

    while priority_queue:

        current_distance, current_node = heapq.heappop(
            priority_queue
        )

        if current_distance > distances[current_node]:
            continue

        if current_node == destination:
            break

        for neighbor, weight in graph[current_node]:

            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:

                distances[neighbor] = new_distance
                previous[neighbor] = current_node

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    if distances[destination] == float("inf"):
        return [], float("inf")

    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    return path, distances[destination]
def greedy_schedule(graph, start, deliveries):

    if start not in graph:
        raise ValueError("Invalid starting location")

    pending = set(deliveries)

    if not pending.issubset(graph):
        raise ValueError("Invalid delivery location")

    pending.discard(start)

    current = start
    schedule = [start]
    full_route = [start]
    total_distance = 0

    while pending:

        nearest = None
        shortest_distance = float("inf")
        best_path = []

        for location in sorted(pending):

            path, distance = dijkstra(
                graph, current, location
            )

            if distance < shortest_distance:
                shortest_distance = distance
                nearest = location
                best_path = path

        if nearest is None:
            raise ValueError("Unreachable delivery locations")

        schedule.append(nearest)
        full_route.extend(best_path[1:])
        total_distance += shortest_distance

        pending.remove(nearest)
        current = nearest

    return schedule, full_route, total_distance

def dijkstra_all(graph, source):

    if source not in graph:
        raise ValueError("Invalid source location")

    distances = {
        node: float("inf") for node in graph
    }

    previous = {
        node: None for node in graph
    }

    distances[source] = 0
    queue = [(0, source)]

    while queue:

        distance, node = heapq.heappop(queue)

        if distance > distances[node]:
            continue

        for neighbor, weight in graph[node]:

            new_distance = distance + weight

            if new_distance < distances[neighbor]:

                distances[neighbor] = new_distance
                previous[neighbor] = node

                heapq.heappush(
                    queue,
                    (new_distance, neighbor)
                )

    return distances, previous


def optimized_greedy(graph, start, deliveries):

    if start not in graph:
        raise ValueError("Invalid starting location")

    pending = set(deliveries)

    if not pending.issubset(graph):
        raise ValueError("Invalid delivery location")

    pending.discard(start)

    current = start
    schedule = [start]
    full_route = [start]
    total_distance = 0

    while pending:

        distances, previous = dijkstra_all(
            graph, current
        )

        nearest = min(
            pending,
            key=lambda node: (distances[node], node)
        )

        if distances[nearest] == float("inf"):
            raise ValueError(
                "Unreachable delivery locations"
            )

        path = []
        node = nearest

        while node is not None:
            path.append(node)
            node = previous[node]

        path.reverse()

        schedule.append(nearest)
        full_route.extend(path[1:])
        total_distance += distances[nearest]

        pending.remove(nearest)
        current = nearest

    return schedule, full_route, total_distance

if __name__ == "__main__":

    network = DeliveryGraph()

    filename = Path(__file__).with_name("delivery_data.csv")

    network.load_data(filename)

    path, distance = dijkstra(network.graph, "A", "H")

    print("\nSHORTEST PATH OPTIMIZATION")
    print("-" * 40)
    print("Source: A (Warehouse)")
    print("Destination: H")
    print("Shortest Path:", " -> ".join(path))
    print("Total Distance:", distance, "km")
    print("Algorithm: Dijkstra")
    print("\nGREEDY DELIVERY SCHEDULING")
    print("-" * 40)

    deliveries = ["B", "C", "D", "E", "F", "G", "H"]

    schedule, route, total = greedy_schedule(
        network.graph, "A", deliveries
    )

    print("Delivery Order:", " -> ".join(schedule))
    print("Complete Route:", " -> ".join(route))
    print("Total Distance:", total, "km")
    print("Completed Deliveries:", len(schedule) - 1)
    print("Algorithm: Greedy Nearest Neighbor")