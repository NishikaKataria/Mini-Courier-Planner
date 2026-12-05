import json
import time

from algorithms.sorting import merge_sort, quick_sort
from algorithms.knapsack import knapsack


# Load dataset

with open("datasets/small.json", "r") as file:
    data = json.load(file)

parcels = data["parcels"]
capacity = data["capacity"]

print("=" * 50)
print("          MINI COURIER PLANNER")
print("=" * 50)

print("Vehicle Capacity:", capacity, "kg")
print("Starting Point:", data["depot"])
print("Total Parcels:", len(parcels))


# Original parcel details

print("\nORIGINAL PARCELS")
print("ID Weight Priority Deadline Destination")

for p in parcels:
    print(p["id"], p["weight"], p["priority"],
          p["deadline"], p["destination"])


# Merge Sort

start = time.perf_counter()

sorted_parcels = merge_sort(parcels)

merge_time = time.perf_counter() - start

print("\nSORTED PARCELS - MERGE SORT")
print("ID Weight Priority Deadline Destination")

for p in sorted_parcels:
    print(p["id"], p["weight"], p["priority"],
          p["deadline"], p["destination"])


# Quick Sort

start = time.perf_counter()

quick_sorted = quick_sort(parcels)

quick_time = time.perf_counter() - start

print("\nSORTED PARCELS - QUICK SORT")

for p in quick_sorted:
    print(p["id"], p["weight"], p["priority"],
          p["deadline"], p["destination"])


# 0/1 Knapsack

start = time.perf_counter()

selected, total_weight, total_priority, dp = knapsack(
    sorted_parcels, capacity
)

knapsack_time = time.perf_counter() - start

print("\nOPTIMIZED PACKING PLAN")
print("ID Weight Priority Destination")

for p in selected:
    print(p["id"], p["weight"],
          p["priority"], p["destination"])

print("\nTotal Selected Parcels:", len(selected))
print("Total Weight:", total_weight, "kg")
print("Maximum Priority:", total_priority)
print("Remaining Capacity:", capacity - total_weight, "kg")


# DP Table

print("\nKNAPSACK DP TABLE")

for row in dp:
    print(" ".join(map(str, row)))


# Runtime comparison

print("\nRUNTIME ANALYSIS")

print(f"Merge Sort: {merge_time:.8f} seconds")
print(f"Quick Sort: {quick_time:.8f} seconds")
print(f"Knapsack: {knapsack_time:.8f} seconds")

print("\nSorting Results Match:", sorted_parcels == quick_sorted)

print("=" * 50)

# PHASE 3 - ROUTE PLANNING

from algorithms.dijkstra import build_graph, dijkstra, get_path
from algorithms.tsp import nearest_neighbor_tsp

import matplotlib.pyplot as plt
import networkx as nx
import os


# Build customer graph

graph = build_graph(data["edges"])
depot = data["depot"]

print("\nCUSTOMER GRAPH - ADJACENCY LIST")

for node in sorted(graph):
    print(node, ":", graph[node])


# Dijkstra shortest paths

start = time.perf_counter()

distances, parents = dijkstra(graph, depot)

dijkstra_time = time.perf_counter() - start

print("\nDIJKSTRA SHORTEST PATH REPORT")
print("Source:", depot)
print("Destination | Distance | Path")

for node in sorted(graph):
    if distances[node] == float("inf"):
        print(node, "| INF | None")
    else:
        path = get_path(parents, node)

        print(
            node, "|",
            distances[node], "km |",
            " -> ".join(path)
        )


# Selected parcel destinations

destinations = [p["destination"] for p in selected]

print("\nSELECTED DELIVERY DESTINATIONS")
print(", ".join(destinations))


# Nearest Neighbor TSP

start = time.perf_counter()

route, full_path, total_distance = nearest_neighbor_tsp(
    graph, depot, destinations
)

tsp_time = time.perf_counter() - start

print("\nDELIVERY ROUTE REPORT")

print("Delivery Stop Order:")
print(" -> ".join(route))

print("\nActual Road Path:")
print(" -> ".join(full_path))

print("\nTotal Delivery Distance:", total_distance, "km")
print("Total Parcels Delivered:", len(selected))

print("\nROUTE PLANNING RUNTIME")
print(f"Dijkstra: {dijkstra_time:.8f} seconds")
print(f"TSP: {tsp_time:.8f} seconds")


# Graph Visualization

os.makedirs("outputs", exist_ok=True)

G = nx.Graph()

for u, v, weight in data["edges"]:
    G.add_edge(u, v, weight=weight)

pos = nx.spring_layout(G, seed=42)

plt.figure(figsize=(10, 7))

node_colors = []

for node in G.nodes():
    if node == depot:
        node_colors.append("orange")
    elif node in destinations:
        node_colors.append("lightgreen")
    else:
        node_colors.append("lightblue")

nx.draw(
    G,
    pos,
    with_labels=True,
    node_color=node_colors,
    node_size=1800,
    font_size=11,
    font_weight="bold",
    edge_color="gray"
)

edge_labels = nx.get_edge_attributes(G, "weight")

nx.draw_networkx_edge_labels(
    G, pos, edge_labels=edge_labels
)

plt.title("Mini Courier Planner - Customer Graph")

plt.savefig(
    "outputs/customer_graph.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# Delivery Route Visualization

plt.figure(figsize=(10, 7))

nx.draw(
    G,
    pos,
    with_labels=True,
    node_color=node_colors,
    node_size=1800,
    font_weight="bold",
    edge_color="lightgray"
)

route_edges = list(zip(full_path, full_path[1:]))

nx.draw_networkx_edges(
    G,
    pos,
    edgelist=route_edges,
    edge_color="red",
    width=3
)

nx.draw_networkx_edge_labels(
    G, pos, edge_labels=edge_labels
)

plt.title(
    f"Delivery Route - Total Distance: {total_distance} km"
)

plt.savefig(
    "outputs/delivery_route.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nGraph saved: outputs/customer_graph.png")
print("Route saved: outputs/delivery_route.png")

print("\nROUTE PLANNING COMPLETED")
print("=" * 50)