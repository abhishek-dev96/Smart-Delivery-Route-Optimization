import time
import pandas as pd
from pathlib import Path

from graph import DeliveryGraph
from algorithms import optimized_greedy


def create_test_graph(size):

    network = DeliveryGraph()

    for i in range(size):
        network.add_location(str(i))

    for i in range(size - 1):
        network.add_road(
            str(i), str(i + 1), 2
        )

    for i in range(size - 2):
        network.add_road(
            str(i), str(i + 2), 5
        )

    return network


def measure_runtime(function, *args):

    timings = []

    for _ in range(5):

        start = time.perf_counter()

        function(*args)

        end = time.perf_counter()

        timings.append((end - start) * 1000)

    return sum(timings) / len(timings)


def run_comparison():

    folder = Path(__file__).parent

    baseline = pd.read_csv(
        folder / "benchmark_results.csv"
    )

    results = []

    for _, row in baseline.iterrows():

        size = int(row["Locations"])

        network = create_test_graph(size)

        deliveries = [
            str(i) for i in range(1, size)
        ]

        before = float(row["Greedy (ms)"])

        after = measure_runtime(
            optimized_greedy,
            network.graph,
            "0",
            deliveries
        )

        improvement = (
            (before - after) / before
        ) * 100

        speedup = before / after

        results.append({
            "Locations": size,
            "Before (ms)": before,
            "After (ms)": round(after, 4),
            "Improvement (%)": round(improvement, 2),
            "Speedup (x)": round(speedup, 2)
        })

    return pd.DataFrame(results)


if __name__ == "__main__":

    print("\nBEFORE VS AFTER OPTIMIZATION")
    print("-" * 65)

    results = run_comparison()

    print(results.to_string(index=False))

    filename = Path(__file__).with_name(
        "optimization_results.csv"
    )

    results.to_csv(filename, index=False)

    print("\nOptimization benchmark completed!")
    print("Results saved to optimization_results.csv")
    import matplotlib.pyplot as plt

    plt.figure(figsize=(10, 6))

    plt.plot(
        results["Locations"],
        results["Before (ms)"],
        marker="o",
        color="red",
        linewidth=2,
        label="Before Optimization"
    )

    plt.plot(
        results["Locations"],
        results["After (ms)"],
        marker="o",
        color="green",
        linewidth=2,
        label="After Optimization"
    )

    plt.title("Algorithm Performance Comparison")
    plt.xlabel("Number of Delivery Locations")
    plt.ylabel("Execution Time (ms)")

    plt.yscale("log")

    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        Path(__file__).parent /
        "performance_comparison.png",
        dpi=300
    )

    plt.show()