import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

from math import sqrt
from os import system


def generate_points_from_data(
    data_file_name: str,
) -> tuple[list[int], list[int], list[int]]:
    df = pd.read_csv(data_file_name)
    df = df[df["Wind-sea"] != -99]  # Only Consider WATER NODES

    longitude = df["Lon"].to_list()
    latitude = df["Lat"].to_list()

    len_points = len(longitude)

    # Store all points, i.e. Water + Land Nodes' Co-ordinates
    points = set()
    for i in range(len_points):
        points.add((longitude[i], latitude[i]))
    points = list(points)

    len_points = len(points)
    water_nodes = points.copy()

    # Since we know all water nodes(Stored in points & water_nodes variable), rest of 'em are land nodes
    # Generate all possible nodes co-ordinates & check whether they're water nodes or not
    # Also Longitudes & Latitudes're in Arithmetic Progression with Common Diff as 3.4 in Longitudes(x) & 2 in latitudes(y)

    x = np.arange(66, 96.6 + 3.4, 3.4)
    x = list(map(lambda x: round(x, 2), x))

    y = np.arange(6, 24 + 2, 2)
    y = list(map(lambda y: round(y, 2), y))

    land_nodes = []

    for i in x:
        for j in y:
            if (i, j) not in water_nodes:
                points.append((i, j))
                land_nodes.append((i, j))

    points = sorted(points, key=lambda x: x[0])
    points = sorted(points, key=lambda x: x[1], reverse=True)

    return points, water_nodes, land_nodes


def create_adjacency_mat_from_points(
    points: list[int], water_nodes: list[int], land_nodes: list[int]
):
    # Create Graph(Adjacency Matrix) from Points
    len_points = len(points)
    graph = np.zeros((len_points, len_points))

    for i in range(len_points):
        x = points[i][0]  # Longitude
        y = points[i][1]  # Latitude

        if (x, y) in land_nodes:
            continue

        if (x, round(y + 2, 1)) in water_nodes:
            # print("Node on Top")
            graph[i][i - 10] = 2
            graph[i - 10][i] = 2
        if (x, round(y - 2, 1)) in water_nodes:
            # print("Node on Bottom")
            graph[i][i + 10] = 2
            graph[i + 10][i] = 2
        if (round(x - 3.4, 1), y) in water_nodes:
            # print("Node on Left")
            graph[i][i - 1] = 3.4
            graph[i - 1][i] = 3.4
        if (round(x + 3.4, 1), y) in water_nodes:
            # print("Node on Right")
            graph[i][i + 1] = 3.4
            graph[i + 1][i] = 3.4
        if (round(x + 3.4, 1), round(y + 2, 1)) in water_nodes:
            # print("Node on Upper Right Diagonal")
            graph[i][i - 9] = 3.94
            graph[i - 9][i] = 3.94
        if (round(x - 3.4, 1), round(y + 2, 1)) in water_nodes:
            # print("Node on Upper Left Diagonal")
            graph[i][i - 11] = 3.94
            graph[i - 11][i] = 3.94
        if (round(x + 3.4, 1), round(y - 2, 1)) in water_nodes:
            # print("Node on Lower Right Diagonal")
            graph[i][i + 11] = 3.94
            graph[i + 11][i] = 3.94
        if (round(x - 3.4, 1), round(y - 2, 1)) in water_nodes:
            # print("Node on Lower Left Diagonal")
            graph[i][i + 9] = 3.94
            graph[i + 9][i] = 3.94

    return graph


def generate_heuristic_vals(
    destination: int,
    points: list[int],
    land_nodes: list[int],
) -> list[int]:
    heuristic_val = []

    destination_coords = points[destination]
    x_destination = destination_coords[0]
    y_destination = destination_coords[1]

    # HEURISTIC VALUES LIST MUST BE IN CORRECT ORDER
    for p in points:
        if p in land_nodes:
            heuristic_val.append(0)
            continue

        x = p[0]
        y = p[1]

        # Applying Euclidian Distance Formula
        dist = round(sqrt((x_destination - x) ** 2 + (y_destination - y) ** 2), 1)
        heuristic_val.append(dist)
    return heuristic_val


def a_star(
    source: int, destination: int, graph: list[list[int]]
) -> tuple[list[int], int, int]:
    num_nodes = len(graph)
    explored_nodes = []
    prev_shortest_nodes = [-1 for _ in range(num_nodes)]
    shortest_dist = [INF for _ in range(num_nodes)]

    shortest_dist[source] = 0
    curr_node = source
    iterations = 0

    def stopping_condition() -> bool:
        if num_nodes == len(explored_nodes):
            return False
        min_dist = INF
        for i in range(num_nodes):
            if (
                i not in explored_nodes
                and shortest_dist[i] + heuristic_val[i] < min_dist
            ):
                min_dist = shortest_dist[i] + heuristic_val[i]
        if min_dist > shortest_dist[destination]:
            return False
        return True

    while stopping_condition():
        iterations += 1
        min_node = -1
        min_distance = INF

        for i in range(num_nodes):
            # Distance b'twin Current Node & ith Node
            dist = graph[curr_node][i]

            # Update shortest_path & prev_shortest_nodes if the distance is smaller
            if dist > 0 and shortest_dist[curr_node] + dist < shortest_dist[i]:
                shortest_dist[i] = shortest_dist[curr_node] + dist
                prev_shortest_nodes[i] = curr_node

                # ONLY USED WHEN HEURISTIC VALUES'RE NOT PROPER
                # If the shortest distance of node which is refering to another node is changed
                # Then update shortest Distance of all references
                if i in prev_shortest_nodes:
                    indexes = [idx for idx, val in enumerate(prev_shortest_nodes) if val == i]
                    for idx in indexes:
                        shortest_dist[idx] = shortest_dist[i] + graph[i][idx]

            # Find Unexplored Node with Min Distance to decide which node to explore next
            if (
                i not in explored_nodes
                and shortest_dist[i] + heuristic_val[i] < min_distance
            ):
                min_node = i
                min_distance = shortest_dist[i] + heuristic_val[i]

        explored_nodes.append(curr_node)
        curr_node = min_node

    # Add all nodes which were in shortest route
    paths = [destination]
    i = destination
    while True:
        if prev_shortest_nodes[i] == -1:
            break
        paths.append(prev_shortest_nodes[i])
        i = prev_shortest_nodes[i]

    paths.reverse()
    return paths, shortest_dist[destination], iterations


def plot_nodes_and_route(
    points: list[int],
    land_nodes: list[int],
    water_nodes: list[int],
    paths: list[int],
    shortest_dist: int,
    source: int,
    destination: int,
):
    source_coords = points[source]
    destination_coords = points[destination]

    land_longitude = list(map(lambda x: x[0], land_nodes))
    land_latitude = list(map(lambda x: x[1], land_nodes))

    water_longitude = list(map(lambda x: x[0], water_nodes))
    water_latitude = list(map(lambda x: x[1], water_nodes))

    x_path = []
    y_path = []
    cords_route = []
    for i in paths:
        cords_route.append(points[i])
        x_path.append(points[i][0])
        y_path.append(points[i][1])

    plt.xlabel("Longitude")
    plt.ylabel("Latitude")

    plt.scatter(x=water_longitude, y=water_latitude, label="Water Nodes")
    plt.scatter(x=land_longitude, y=land_latitude, c="red", label="Land Nodes")

    plt.plot(x_path, y_path)
    plt.legend()
    plt.savefig(f"Data/Route {source} - {destination}.png")

    print(f"Source: {source} & Destination: {destination}")
    print(
        f"Source Co-ords: {source_coords} & Destination Co-ords: {destination_coords}"
    )

    print("Shortest Path: " + " -> ".join(map(str, paths)))
    print(f"Shortest Distance: {shortest_dist:.2f} units")
    print(f"Iterations: {iterations}")

    print(
        "\nRoute: (Longitude, Latitude)\n"
        + " -> ".join(f"({x}, {y})" for x, y in cords_route)
    )

    plt.show()


INF = float("inf")

if __name__ == "__main__":
    """
    Steps:
    0. Clear Terminal
    1. Distinguish Water Nodes & Land Nodes from Data
    2. Create Adjacency Matrix from Points, Points = Water Nodes + Land Nodes
    3. Generate Heuristic val based on Euclidean Distance
    4. Apply A Star
    5. Display Output & Plots
    """

    system("cls")

    data_file_name = "Data/Data.csv"
    points, water_nodes, land_nodes = generate_points_from_data(data_file_name)

    graph = create_adjacency_mat_from_points(points, water_nodes, land_nodes)

    source = 0
    destination = 99
    # source = 51
    # destination = 27

    heuristic_val = generate_heuristic_vals(destination, points, land_nodes)

    paths, shortest_dist, iterations = a_star(source, destination, graph)

    plot_nodes_and_route(
        points, land_nodes, water_nodes, paths, shortest_dist, source, destination
    )
