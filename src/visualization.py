
import matplotlib.pyplot as plt
from pathlib import Path


def plot_delivery_route(graph, locations, route):
    coordinates = {
        0: (0, 0),
        1: (-2, 2),
        2: (2, 2),
        3: (-2, -2),
        4: (2, -2),
        5: (4, 0)
    }
    plt.figure(figsize=(10, 7))

    # Draw all road connections
    for node, neighbors in graph.items():
        for neighbor, distance in neighbors.items():
            if node < neighbor:
                x1, y1 = coordinates[node]
                x2, y2 = coordinates[neighbor]

                plt.plot(
                    [x1, x2],
                    [y1, y2],
                    color="gray",
                    alpha=0.5,
                    linewidth=1.5
                )

                mid_x = (x1 + x2) / 2
                mid_y = (y1 + y2) / 2

                plt.text(
                    mid_x, mid_y,
                    str(distance) + " km",
                    fontsize=8
                )

    # Draw delivery route
    for i in range(len(route) - 1):
        start = coordinates[route[i]]
        end = coordinates[route[i + 1]]

        plt.plot(
            [start[0], end[0]],
            [start[1], end[1]],
            color="red",
            linewidth=2.5
        )

    # Draw locations
    for node, name in locations.items():
        x, y = coordinates[node]

        plt.scatter(x, y, s=150, zorder=3)
        plt.text(
            x, y + 0.25,
            name,
            ha="center",
            fontsize=9
        )

    plt.title("Mini Courier Planner - Delivery Route")
    plt.xlabel("Map X Coordinate")
    plt.ylabel("Map Y Coordinate")
    plt.grid(alpha=0.2)
    plt.tight_layout()

    output_dir = Path("reports")
    output_dir.mkdir(exist_ok=True)

    plt.savefig(
        output_dir / "delivery_route.png",
        dpi=300
    )

    plt.close()

    print("\nDelivery route graph saved in reports/delivery_route.png")
