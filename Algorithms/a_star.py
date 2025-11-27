from os import system

system("cls")


def display_matrix(graph: list[list[int]]) -> None:
    for row in graph:
        for element in row:
            print(element, end=" ")
        print()
    print()


def a_star(
    graph: list[list[int]],
    source_idx: int,
    destination_idx: int,
    heuristic_val: list[int],
) -> tuple[list[str], float, int]:
    INF = float("inf")
    num_nodes = len(graph)

    shortest_dist = [INF for _ in range(num_nodes)]
    prev_node = [-1 for _ in range(num_nodes)]
    visited_nodes = set()

    shortest_dist[source_idx] = 0
    start = source_idx
    iterations = 0

    def stopping_condition() -> bool:
        if num_nodes == len(visited_nodes):
            return False

        min_dist = INF
        for i in range(num_nodes):
            if (
                i not in visited_nodes
                and shortest_dist[i] + heuristic_val[i] < min_dist
            ):
                min_dist = shortest_dist[i] + heuristic_val[i]

        if min_dist > shortest_dist[destination_idx]:
            return False
        return True

    while stopping_condition():
        iterations += 1
        visited_nodes.add(start)

        # Next Node'll be the nearest Node
        min_dist = INF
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
                shortest_dist[i] + heuristic_val[i] < min_dist
                and i not in visited_nodes
            ):
                min_dist = shortest_dist[i] + heuristic_val[i]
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
    return shortest_path, shortest_dist[destination_idx], iterations


# graph = [
#     # S  A  B  C  D
#     [0, 1, 4, 0, 0],  # S
#     [0, 0, 2, 5, 12],  # A
#     [0, 0, 0, 2, 0],  # B
#     [0, 0, 0, 0, 3],  # C
#     [0, 0, 0, 0, 0],  # D
# ]

# heuristic = [7, 6, 2, 1, 0]

graph = [
    [0, 0, 3, 0, 0, 2, 0],
    [0, 0, 0, 1, 2, 6, 2],
    [3, 0, 0, 4, 1, 2, 0],
    [0, 1, 4, 0, 0, 0, 0],
    [0, 2, 1, 0, 0, 3, 0],
    [2, 6, 2, 0, 3, 0, 5],
    [0, 2, 0, 0, 0, 5, 0],
]
heuristic_val = [12, 0, 8, 3.5, 5, 8, 3]

print("Graph: ")
display_matrix(graph)

source = 0
destination = 1

print(f"Source: {source}")
print(f"Destination: {destination}")

shortest_path, distance, iterations = a_star(graph, source, destination, heuristic_val)

print(f"\nShortest Path: \n{" -> ".join(str(node) for node in shortest_path)}")
print(f"Total Distance: {distance} units")
print(f"Iterations: {iterations}")
