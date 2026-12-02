
import time
import matplotlib.pyplot as plt
from pathlib import Path


def measure_execution_time(function, *args):
    start_time = time.perf_counter()
    result = function(*args)
    end_time = time.perf_counter()

    execution_time = end_time - start_time

    return result, execution_time


def benchmark_algorithm(function, args=(), repetitions=100):
    times = []

    for _ in range(repetitions):
        start_time = time.perf_counter()
        function(*args)
        end_time = time.perf_counter()

        times.append(end_time - start_time)

    return sum(times) / repetitions


def plot_performance(algorithms, execution_times):
    plt.figure(figsize=(9, 6))

    plt.bar(algorithms, execution_times)

    plt.title("Mini Courier Planner - Algorithm Performance")
    plt.xlabel("Algorithms")
    plt.ylabel("Average Execution Time (seconds)")

    plt.tight_layout()

    output_dir = Path("reports")
    output_dir.mkdir(exist_ok=True)

    plt.savefig(output_dir / "performance_benchmark.png", dpi=300)
    plt.close()

    print("\nPerformance graph saved in reports/performance_benchmark.png")
