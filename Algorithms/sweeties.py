from os import system

system("cls")

"""
    A Star = Dijkstra on Steriods
    Output of both graphs're same but A Star computes output in less iterations.

    The only difference in A Star & Dijkstra is the way next node to visit is decided
    
    -> In Dijkstra, we visit next node which is nearest to visited nodes
    despite it's leading us in opposite direction of destination & extra iterations.
    
    -> But in A Star, due to heuristic value, the same thing'll be heavily punished
    & we won't traverse in opposite direction, leading us in minimal iterations.

    Q. A Star takes less iteration, but why does it takes same iterations in this example ?
    A. This is simple & basic example, A star shines when the graph is meshed.
"""


def dijkstra(
    graph: list[list[int]], source_idx: int, destination_idx: int
) -> tuple[list[str], float]:
    inf = float("inf")
    num_nodes = len(graph)

    shortest_dist = [inf for _ in range(num_nodes)]
    prev_node = [-1 for _ in range(num_nodes)]
    visited_nodes = set()

    shortest_dist[source_idx] = 0
    start = source_idx
    iterations = 0

    def stopping_condition() -> bool:
        if num_nodes == len(visited_nodes):
            return False

        min_dist = inf
        for i in range(num_nodes):
            if i not in visited_nodes and shortest_dist[i] < min_dist:
                min_dist = shortest_dist[i]

        if min_dist > shortest_dist[destination_idx]:
            return False
        return True

    while stopping_condition():
        iterations += 1
        visited_nodes.add(start)

        min_dist = inf
        min_idx = -1

        for i in range(num_nodes):
            distance = graph[start][i]
            if distance and distance + shortest_dist[start] < shortest_dist[i]:
                shortest_dist[i] = distance + shortest_dist[start]
                prev_node[i] = start

            if shortest_dist[i] < min_dist and i not in visited_nodes:
                min_dist = shortest_dist[i]
                min_idx = i

        if min_idx == -1:
            break

        start = min_idx

    start = destination_idx
    shortest_path = []
    while True:
        shortest_path.append(start)
        if prev_node[start] == -1:
            break
        start = prev_node[start]

    shortest_path.reverse()
    print(f"Iterations: {iterations}")
    return shortest_path, shortest_dist[destination_idx]


def a_star(
    graph: list[list[int]],
    source_idx: int,
    destination_idx: int,
    heuristic_vals: list[int],
) -> tuple[list[str], float]:
    inf = float("inf")
    num_nodes = len(graph)

    shortest_dist = [inf for _ in range(num_nodes)]
    prev_node = [-1 for _ in range(num_nodes)]
    visited_nodes = set()

    shortest_dist[source_idx] = 0
    start = source_idx
    iterations = 0

    def stopping_condition() -> bool:
        if num_nodes == len(visited_nodes):
            return False

        min_dist = inf
        for i in range(num_nodes):
            if (
                i not in visited_nodes
                and shortest_dist[i] + heuristic_vals[i] < min_dist
            ):
                min_dist = shortest_dist[i] + heuristic_vals[i]

        if min_dist > shortest_dist[destination_idx]:
            return False
        return True

    while stopping_condition():
        iterations += 1
        visited_nodes.add(start)

        # Next Node'll be the nearest Node
        min_dist = inf
        min_idx = -1

        for i in range(num_nodes):
            distance = graph[start][i]
            if distance and distance + shortest_dist[start] < shortest_dist[i]:
                shortest_dist[i] = distance + shortest_dist[start]
                prev_node[i] = start

                # If the shortest distance of node which is refering to another node is changed
                # Then update shortest Distance of all references
                if i in prev_node:
                    indexes = [idx for idx, val in enumerate(prev_node) if val == i]
                    for idx in indexes:
                        shortest_dist[idx] = shortest_dist[i] + graph[i][idx]

            if (
                shortest_dist[i] + heuristic_vals[i] < min_dist
                and i not in visited_nodes
            ):
                min_dist = shortest_dist[i] + heuristic_vals[i]
                min_idx = i

        if min_idx == -1:
            break
        start = min_idx
        # print(f"Shortest Distance: {shortest_dist}, Visited Nodes: {visited_nodes}")
        # print(f"Next Node: {start}")

    start = destination_idx
    shortest_path = []
    while True:
        shortest_path.append(start)
        if prev_node[start] == -1:
            break
        start = prev_node[start]

    shortest_path.reverse()
    print(f"Iterations: {iterations}")
    return shortest_path, shortest_dist[destination_idx]


sweeties = [
    "Delhi",
    "Jaipur",
    "Ahmedabad",
    "Nagpur",
    "Kolkata",
    "Hyderabad",
    "Mumbai",
    "Goa",
]

# Heuristic val is calculted based on displacement b'twin 2 cities
heuristic_vals = [
    [0, 235, 775, 852, 1305, 1266, 1153, 1515],
    [235, 0, 534, 722, 1359, 1088, 914, 1297],
    [775, 534, 0, 706, 1617, 876, 441, 871],
    [852, 722, 706, 0, 964, 422, 844, 845],
    [1305, 1359, 1617, 964, 0, 1180, 1652, 2187],
    [1266, 1088, 876, 422, 1180, 0, 617, 530],
    [1153, 914, 441, 844, 1652, 617, 0, 435],
    [1515, 1297, 871, 845, 2187, 530, 435, 0],
]


graph = [
    [00.0, 09.1, 00.0, 00.0, 00.0, 00.0, 00.0, 00.0],
    [09.1, 00.0, 08.1, 00.0, 00.0, 00.0, 00.0, 00.0],
    [00.0, 08.1, 00.0, 07.9, 00.0, 00.0, 10.9, 00.0],
    [00.0, 00.0, 07.9, 00.0, 09.7, 07.9, 00.0, 00.0],
    [00.0, 00.0, 00.0, 09.7, 00.0, 08.8, 00.0, 00.0],
    [00.0, 00.0, 00.0, 07.9, 08.8, 00.0, 08.1, 00.0],
    [00.0, 00.0, 10.9, 00.0, 00.0, 08.1, 00.0, 10.6],
    [00.0, 00.0, 00.0, 00.0, 00.0, 00.0, 10.6, 00.0],
]

source = "Delhi"
destination = "Goa"

source_idx = sweeties.index(source)
destination_idx = sweeties.index(destination)

print(f"Source: {source}")
print(f"Destination: {destination}")

# shortest_path, distance = dijkstra(graph, source_idx, destination_idx)
shortest_path, distance = a_star(
    graph, source_idx, destination_idx, heuristic_vals[destination_idx]
)
shortest_path = [sweeties[i] for i in shortest_path]
pathStr = " -> ".join(shortest_path)

print(f"\nShortest Path: \n{pathStr}")
print(f"Total Distance: {distance} km")
