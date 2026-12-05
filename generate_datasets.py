import json
import random

random.seed(42)


def generate_dataset(filename, count, capacity):

    parcels = []
    edges = []

    destinations = [
        f"C{i}" for i in range(1, count + 1)
    ]

    for i in range(count):
        parcels.append({
            "id": f"P{i + 1}",
            "weight": random.randint(2, 10),
            "priority": random.randint(1, 10),
            "deadline": random.randint(1, 20),
            "destination": destinations[i]
        })

    nodes = ["Depot"] + destinations

    # Create a connected graph
    for i in range(len(nodes) - 1):
        edges.append([
            nodes[i],
            nodes[i + 1],
            random.randint(2, 15)
        ])

    # Add additional roads
    for i in range(len(nodes)):
        for j in range(i + 2, len(nodes)):
            if random.random() < 0.25:
                edges.append([
                    nodes[i],
                    nodes[j],
                    random.randint(2, 20)
                ])

    data = {
        "capacity": capacity,
        "depot": "Depot",
        "parcels": parcels,
        "edges": edges
    }

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

    print(f"Dataset created: {filename}")
    print(f"Total Parcels: {count}")
    print(f"Vehicle Capacity: {capacity} kg")
    print(f"Total Edges: {len(edges)}")
    print()


generate_dataset("datasets/medium.json", 15, 30)
generate_dataset("datasets/large.json", 30, 50)