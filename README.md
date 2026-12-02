
# Mini Courier Planner

An algorithm-based courier delivery planning system developed using Python.

## Project Overview

Mini Courier Planner helps organize parcels, select valuable parcels within vehicle capacity, calculate shortest delivery paths, and plan a delivery tour.

## Features

- Parcel sorting using Merge Sort
- Optimal parcel selection using 0/1 Knapsack Dynamic Programming
- Shortest path calculation using Dijkstra's Algorithm
- Delivery tour planning using Nearest Neighbor Heuristic
- Execution time benchmarking
- Delivery route and performance visualizations

## Algorithms Used

| Algorithm | Purpose |
|---|---|
| Merge Sort | Sort parcels by priority and deadline |
| 0/1 Knapsack | Select parcels within 25 kg capacity |
| Dijkstra | Calculate shortest distances |
| Nearest Neighbor | Plan delivery tour |
| Benchmarking | Measure execution time |

## Project Structure

```text
Mini-Courier-Planner/
├── data/
│   └── sample_dataset.json
├── reports/
│   ├── delivery_route.png
│   └── performance_benchmark.png
├── src/
│   ├── models.py
│   ├── sorting.py
│   ├── knapsack_dp.py
│   ├── graph_routing.py
│   ├── benchmark.py
│   ├── visualization.py
│   └── main.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3
- Matplotlib

## Installation

```bash
git clone YOUR_REPOSITORY_URL
cd Mini-Courier-Planner

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

## Run the Project

```bash
python -m src.main
```

## Sample Results

- Vehicle Capacity: 25 kg
- Selected Parcel Weight: 25 kg
- Total Parcel Value: 300
- Delivery Tour Distance: 37 km

## Visualizations

### Delivery Route

![Delivery Route](reports/delivery_route.png)

### Performance Benchmark

![Performance Benchmark](reports/performance_benchmark.png)

## Technologies Used

- Python
- Data Structures and Algorithms
- Dynamic Programming
- Graph Algorithms
- Matplotlib
- Git and GitHub

## Author

Mayank Sharma

B.Tech CSE AI & ML  
K.R. Mangalam University  
Gurugram, Haryana, India
