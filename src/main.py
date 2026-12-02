
import json
from pathlib import Path

from src.visualization import plot_delivery_route
from src.models import Parcel
from src.sorting import merge_sort
from src.knapsack_dp import knapsack
from src.graph_routing import dijkstra, nearest_neighbor
from src.benchmark import measure_execution_time, benchmark_algorithm, plot_performance


def load_data():
    file_path = Path(__file__).parent.parent / "data" / "sample_dataset.json"

    with open(file_path, "r") as file:
        return json.load(file)


def main():
    data = load_data()

    parcels = [
        Parcel(**parcel)
        for parcel in data["parcels"]
    ]

    capacity = data["capacity"]

    graph = {
        int(node): {
            int(neighbor): distance
            for neighbor, distance in connections.items()
        }
        for node, connections in data["graph"].items()
    }

    locations = {
        int(key): value
        for key, value in data["locations"].items()
    }

    print("\n===== MINI COURIER PLANNER =====")

    sorted_parcels, sorting_time = measure_execution_time(
        merge_sort, parcels
    )

    print("\n1. PARCELS SORTED BY PRIORITY")

    for parcel in sorted_parcels:
        print(
            parcel.parcel_id,
            "| Priority:", parcel.priority_tier,
            "| Deadline:", parcel.deadline_hours,
            "hours"
        )

    (selected, total_value), knapsack_time = measure_execution_time(
        knapsack, sorted_parcels, capacity
    )

    print("\n2. OPTIMAL PARCEL SELECTION")
    print("Vehicle Capacity:", capacity, "kg")

    for parcel in selected:
        print(parcel.parcel_id, "| Weight:", parcel.weight, "kg")

    print("Total Weight:", sum(p.weight for p in selected), "kg")
    print("Total Parcel Value:", total_value)

    distances, previous = dijkstra(graph, 0)

    print("\n3. SHORTEST DISTANCES FROM CENTRAL HUB")

    for node, distance in distances.items():
        print(locations[node], ":", distance, "km")

    route, route_distance = nearest_neighbor(graph, 0)

    # Generate delivery route visualization
    plot_delivery_route(graph, locations, route)

    print("\n4. DELIVERY TOUR")

    for node in route:
        print(locations[node], end=" -> ")

    print("\nTotal Tour Distance:", route_distance, "km")

    print("\n5. PERFORMANCE")
    print("Merge Sort:", sorting_time, "seconds")
    print("Knapsack DP:", knapsack_time, "seconds")
    merge_avg = benchmark_algorithm(merge_sort, (parcels,))
    knapsack_avg = benchmark_algorithm(knapsack, (sorted_parcels, capacity))

    algorithms = ["Merge Sort", "Knapsack DP"]
    execution_times = [merge_avg, knapsack_avg]

    plot_performance(algorithms, execution_times)

    print("\nAverage Benchmark Results:")
    print("Merge Sort:", merge_avg, "seconds")
    print("Knapsack DP:", knapsack_avg, "seconds")


if __name__ == "__main__":
    main()
