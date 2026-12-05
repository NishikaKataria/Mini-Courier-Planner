import json
import time
import csv
import matplotlib.pyplot as plt

from algorithms.sorting import merge_sort, quick_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import build_graph, dijkstra
from algorithms.tsp import nearest_neighbor_tsp


datasets = ["small", "medium", "large"]
results = []


def measure_time(function, *args):
    start = time.perf_counter()
    output = function(*args)
    end = time.perf_counter()

    return output, end - start


print("=" * 70)
print("MINI COURIER PLANNER - PERFORMANCE ANALYSIS")
print("=" * 70)

for name in datasets:

    with open(f"datasets/{name}.json", "r") as file:
        data = json.load(file)

    parcels = data["parcels"]
    capacity = data["capacity"]
    depot = data["depot"]
    graph = build_graph(data["edges"])

    # Merge Sort
    merged, merge_time = measure_time(
        merge_sort, parcels.copy()
    )

    # Quick Sort
    quick, quick_time = measure_time(
        quick_sort, parcels.copy()
    )

    # Knapsack
    packing, knapsack_time = measure_time(
        knapsack, merged, capacity
    )

    selected, total_weight, total_priority, dp = packing

    # Dijkstra
    shortest_paths, dijkstra_time = measure_time(
        dijkstra, graph, depot
    )

    # Selected delivery destinations
    destinations = [
        p["destination"] for p in selected
    ]

    # TSP
    delivery, tsp_time = measure_time(
        nearest_neighbor_tsp,
        graph,
        depot,
        destinations
    )

    route, full_path, total_distance = delivery

    results.append({
        "Dataset": name.capitalize(),
        "Parcels": len(parcels),
        "Merge Sort": merge_time,
        "Quick Sort": quick_time,
        "Knapsack": knapsack_time,
        "Dijkstra": dijkstra_time,
        "TSP": tsp_time,
        "Selected Parcels": len(selected),
        "Total Weight": total_weight,
        "Maximum Priority": total_priority,
        "Delivery Distance": total_distance
    })

    print(f"\nDATASET: {name.upper()}")
    print("-" * 50)

    print("Total Parcels:", len(parcels))
    print("Vehicle Capacity:", capacity, "kg")
    print("Total Vertices:", len(graph))
    print("Total Edges:", len(data["edges"]))

    print("\nAlgorithm Execution Time")

    print(f"Merge Sort: {merge_time:.8f} seconds")
    print(f"Quick Sort: {quick_time:.8f} seconds")
    print(f"Knapsack: {knapsack_time:.8f} seconds")
    print(f"Dijkstra: {dijkstra_time:.8f} seconds")
    print(f"TSP: {tsp_time:.8f} seconds")

    print("\nOptimization Results")

    print("Sorting Results Match:", merged == quick)
    print("Selected Parcels:", len(selected))
    print("Total Weight:", total_weight, "kg")
    print("Maximum Priority:", total_priority)
    print("Delivery Distance:", total_distance, "km")
    print("Delivery Route:", " -> ".join(route))


# Save performance results in CSV

with open("outputs/performance_results.csv", "w",
          newline="") as file:

    writer = csv.DictWriter(
        file, fieldnames=results[0].keys()
    )

    writer.writeheader()
    writer.writerows(results)


# Runtime comparison chart

algorithms = [
    "Merge Sort",
    "Quick Sort",
    "Knapsack",
    "Dijkstra",
    "TSP"
]

plt.figure(figsize=(11, 6))

for algorithm in algorithms:

    plt.plot(
        [r["Parcels"] for r in results],
        [r[algorithm] * 1000 for r in results],
        marker="o",
        linewidth=2,
        label=algorithm
    )

plt.title("Algorithm Runtime Comparison")
plt.xlabel("Number of Parcels")
plt.ylabel("Execution Time (milliseconds)")
plt.xticks([6, 15, 30])
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "outputs/runtime_comparison.png",
    dpi=300
)

plt.close()


# Sorting comparison chart

plt.figure(figsize=(9, 6))

x = range(len(results))

plt.bar(
    [i - 0.18 for i in x],
    [r["Merge Sort"] * 1000 for r in results],
    width=0.36,
    label="Merge Sort"
)

plt.bar(
    [i + 0.18 for i in x],
    [r["Quick Sort"] * 1000 for r in results],
    width=0.36,
    label="Quick Sort"
)

plt.xticks(x, [r["Dataset"] for r in results])
plt.title("Merge Sort vs Quick Sort")
plt.xlabel("Dataset Size")
plt.ylabel("Execution Time (milliseconds)")
plt.legend()
plt.tight_layout()

plt.savefig(
    "outputs/sorting_comparison.png",
    dpi=300
)

plt.close()


print("\n" + "=" * 70)
print("PERFORMANCE TESTING COMPLETED")
print("=" * 70)

print("CSV saved: outputs/performance_results.csv")
print("Chart saved: outputs/runtime_comparison.png")
print("Chart saved: outputs/sorting_comparison.png")