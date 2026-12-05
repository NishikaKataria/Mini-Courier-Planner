# Mini Courier Planner

## Project Overview
Mini Courier Planner is a Python-based delivery optimization system developed using Design and Analysis of Algorithms (DAA). It helps prioritize parcels, optimize vehicle loading, calculate shortest paths and plan efficient delivery routes.

## Objectives
- Sort parcels according to delivery deadlines and priority.
- Maximize parcel priority within vehicle capacity.
- Calculate shortest paths between locations.
- Generate efficient delivery routes.
- Compare algorithm performance across different dataset sizes.

## Algorithms Used

| Algorithm | Technique | Purpose |
|---|---|---|
| Merge Sort | Divide and Conquer | Parcel sorting |
| Quick Sort | Divide and Conquer | Parcel sorting |
| 0/1 Knapsack | Dynamic Programming | Vehicle loading optimization |
| Dijkstra's Algorithm | Greedy | Shortest path calculation |
| Travelling Salesman Problem | Nearest Neighbor Heuristic | Delivery route planning |

## Technologies Used
- Python
- JSON
- Matplotlib
- NetworkX
- CSV
- Visual Studio Code

## Dataset Details

| Dataset | Parcels | Capacity | Edges |
|---|---:|---:|---:|
| Small | 6 | 15 kg | 11 |
| Medium | 15 | 30 kg | 42 |
| Large | 30 | 50 kg | 125 |

## How to Run

Install dependencies:

`pip install -r requirements.txt`

Run the courier planner:

`python3 main.py`

Generate datasets:

`python3 generate_datasets.py`

Run performance testing:

`python3 performance.py`

## Results

| Dataset | Selected Parcels | Total Weight | Maximum Priority | Delivery Distance |
|---|---:|---:|---:|---:|
| Small | 4 | 15 kg | 29 | 23 km |
| Medium | 6 | 28 kg | 37 | 58 km |
| Large | 13 | 50 kg | 86 | 82 km |

## Generated Outputs
- Customer graph visualization
- Delivery route visualization
- Algorithm runtime comparison
- Merge Sort vs Quick Sort comparison
- Performance results CSV

## Limitations
The Nearest Neighbor approach generates an efficient delivery route but does not guarantee a globally optimal TSP solution.

## Conclusion
The project demonstrates the practical application of sorting, dynamic programming, greedy algorithms and graph-based route planning in courier delivery management.