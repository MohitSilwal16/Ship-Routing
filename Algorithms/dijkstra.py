from os import system

system("cls")


def display_matrix(graph: list[list[int]]) -> None:
    for row in graph:
        for element in row:
            print(element, end=" ")
        print()
    print()


def dijkstra(
    graph: list[list[int]], source: int, destination: int
) -> tuple[list[str], float, int]:
    INF = float("inf")
    num_nodes = len(graph)

    shortest_dist = [INF for _ in range(num_nodes)]
    prev_node = [-1 for _ in range(num_nodes)]
    visited_nodes = set()

    shortest_dist[source] = 0
    curr_node = source
    iterations = 0

    def stopping_condition() -> bool:
        if num_nodes == len(visited_nodes):
            return False

        min_dist = INF
        for i in range(num_nodes):
            if i not in visited_nodes and shortest_dist[i] < min_dist:
                min_dist = shortest_dist[i]

        if min_dist > shortest_dist[destination]:
            return False
        return True

    while stopping_condition():
        iterations += 1
        visited_nodes.add(curr_node)

        min_dist = INF
        min_idx = -1

        for i in range(num_nodes):
            distance = graph[curr_node][i]
            if distance and distance + shortest_dist[curr_node] < shortest_dist[i]:
                shortest_dist[i] = distance + shortest_dist[curr_node]
                prev_node[i] = curr_node

            if shortest_dist[i] < min_dist and i not in visited_nodes:
                min_dist = shortest_dist[i]
                min_idx = i

        if min_idx == -1:
            break

        curr_node = min_idx

    curr_node = destination
    shortest_path = []
    while True:
        shortest_path.append(curr_node)
        if prev_node[curr_node] == -1:
            break
        curr_node = prev_node[curr_node]

    shortest_path.reverse()
    return shortest_path, shortest_dist[destination], iterations


# graph = [
#     # 0    1    2     3    4    5    6
#     [0.0, 1.0, 1.0, 1.41, 0.0, 0.0, 0.0],  # 0
#     [1.0, 0.0, 1.41, 1.0, 0.0, 0.0, 0.0],  # 1
#     [1.0, 1.41, 0.0, 1.0, 1.0, 1.41, 0.0],  # 2
#     [1.41, 1.0, 1.0, 0.0, 1.41, 1.0, 0.0],  # 3
#     [0.0, 0.0, 1.0, 1.41, 0.0, 1.0, 0.0],  # 4
#     [0.0, 0.0, 1.41, 1.0, 1.0, 0.0, 1.0],  # 5
#     [0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0],  # 6
# ]
graph = [
    [0, 0, 3, 0, 0, 2, 0],
    [0, 0, 0, 1, 2, 6, 2],
    [3, 0, 0, 4, 1, 2, 0],
    [0, 1, 4, 0, 0, 0, 0],
    [0, 2, 1, 0, 0, 3, 0],
    [2, 6, 2, 0, 3, 0, 5],
    [0, 2, 0, 0, 0, 5, 0],
]

print("Graph: ")
display_matrix(graph)

source = 0
destination = 6

print(f"Source: {source}")
print(f"Destination: {destination}")

shortest_path, distance, iterations = dijkstra(graph, source, destination)

print(f"\nShortest Path: \n{" -> ".join(str(node) for node in shortest_path)}")
print(f"Total Distance: {distance} units")
print(f"Iterations: {iterations}")
