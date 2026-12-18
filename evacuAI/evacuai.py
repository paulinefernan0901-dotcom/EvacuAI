import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

from astar import astar, route_cost
from experiment import run_experiments
from simulation import DEEP, DRY, MODERATE, OBSTRUCTED, SHALLOW

COLORS = ["#f3f4f6", "#bfdbfe", "#60a5fa", "#1d4ed8", "#555555"]
LABELS = ["Dry road", "Shallow flood", "Moderate flood", "Deep flood", "Non-road area"]
COMMUNITY = {
    "none": "Normal roads",
    "partial": "Main road shallow flood",
    "extensive": "Main road deep, north road moderate",
    "unreachable": "All crossings deep",
}
START = (7, 2)
CENTERS = [(7, 12), (2, 9), (12, 12)]


def generate_community(scenario):
    grid = [[OBSTRUCTED] * 15 for _ in range(15)]
    for i in (2, 7, 12):
        for j in range(15):
            grid[i][j] = grid[j][i] = DRY

    if scenario == "partial":
        for col in range(5, 10):
            grid[7][col] = SHALLOW
    if scenario in ("extensive", "unreachable"):
        for col in range(5, 10):
            grid[7][col] = DEEP
        for col in range(5, 8):
            grid[2][col] = MODERATE
    if scenario == "unreachable":
        grid[2][5] = grid[12][5] = DEEP
    return grid


def visualize_community():
    fig, axes = plt.subplots(2, 2, figsize=(10, 10))
    for ax, (scenario, name) in zip(axes.flat, COMMUNITY.items()):
        grid = generate_community(scenario)
        path, expanded = astar(grid, START, CENTERS)
        ax.imshow(grid, cmap=ListedColormap(COLORS), vmin=0, vmax=4)

        if path:
            rows, cols = zip(*path)
            ax.plot(cols, rows, color="#f59e0b", linewidth=3)
            status = f"Length: {len(path) - 1}, cost: {route_cost(grid, path)}"
        else:
            status = "No feasible route"

        ax.scatter(START[1], START[0], c="green", s=180, zorder=5)
        ax.text(START[1], START[0], "S", color="white", ha="center", va="center", zorder=6)
        for number, (row, col) in enumerate(CENTERS, 1):
            ax.scatter(col, row, c="red", s=180, zorder=5)
            ax.text(col, row, f"E{number}", color="white", fontsize=7,
                    ha="center", va="center", zorder=6)

        ax.set_title(f"{name}\n{status}")
        ax.set_xticks([])
        ax.set_yticks([])
        print(scenario, status, f"(expanded {expanded})")

    fig.suptitle("EvacuAI: Hypothetical community simulation")
    handles = [Patch(color=c, label=l) for c, l in zip(COLORS, LABELS)]
    fig.legend(handles=handles, loc="lower center", ncol=5)
    fig.tight_layout(rect=[0, .06, 1, .95])
    fig.savefig("evacuai_community.png", dpi=180)
    plt.show()


if __name__ == "__main__":
    print("1. Randomized experiments\n2. Community visualization\n3. Both")
    choice = input("Select mode: ").strip()
    if choice in ("1", "3"):
        run_experiments()
    if choice in ("2", "3"):
        visualize_community()