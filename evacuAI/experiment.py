
import csv
from statistics import mean, median
from time import perf_counter

from astar import astar, route_cost
from simulation import DRY, FLOOD_RATES, create_map

SIZES = [10, 20, 50, 100]
TRIALS = 30
TIMING_REPEATS = 20


def run_trial(size, scenario, seed):
    grid, start, centers = create_map(size, scenario, seed)

    times = []

    for _ in range(TIMING_REPEATS):
        began = perf_counter()
        path, expanded = astar(grid, start, centers)
        times.append((perf_counter() - began) * 1000)

    return {
        "size": size,
        "scenario": scenario,
        "seed": seed,
        "route_found": path is not None,
        "center": centers.index(path[-1]) + 1 if path else "",
        "path_length": len(path) - 1 if path else "",
        "route_cost": route_cost(grid, path) if path else "",
        "flooded_steps": sum(
            grid[r][c] != DRY for r, c in path
        ) if path else "",
        "astar_expanded": expanded,
        "astar_ms": round(median(times), 4)
    }


def save_results(results, filename):
    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)


def summarize(results):
    summary = []

    for size in SIZES:
        for scenario in FLOOD_RATES:

            rows = [
                r for r in results
                if r["size"] == size
                and r["scenario"] == scenario
            ]

            successful = [
                r for r in rows if r["route_found"]
            ]

            def route_average(key):
                if not successful:
                    return ""
                return round(
                    mean(r[key] for r in successful), 4
                )

            summary.append({
                "grid_size": f"{size}x{size}",
                "scenario": scenario,
                "trials": len(rows),
                "successful_routes": len(successful),
                "success_rate_percent": round(
                    len(successful) / len(rows) * 100, 2
                ),
                "avg_path_length": route_average("path_length"),
                "avg_route_cost": route_average("route_cost"),
                "avg_flooded_steps": route_average("flooded_steps"),
                "avg_expanded_nodes": round(
                    mean(r["astar_expanded"] for r in rows), 2
                ),
                "avg_execution_ms": round(
                    mean(r["astar_ms"] for r in rows), 4
                )
            })

    return summary


def run_experiments():
    results = []

    for size in SIZES:
        for scenario in FLOOD_RATES:

            print(
                f"Running {size}x{size} - {scenario}...",
                flush=True
            )

            for seed in range(TRIALS):
                results.append(
                    run_trial(size, scenario, seed)
                )

    save_results(results, "results_astar.csv")

    summary = summarize(results)
    save_results(summary, "summary_astar.csv")

    print("\nExperiments completed!")
    print(f"Total trials: {len(results)}")
    print("Saved results_astar.csv")
    print("Saved summary_astar.csv")


if __name__ == "__main__":
    run_experiments()
