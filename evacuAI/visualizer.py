import tkinter as tk
from tkinter import ttk

from astar import astar, route_cost
from simulation import (DEEP, DRY, FLOOD_RATES, MODERATE, OBSTRUCTED, SHALLOW,
                        create_map)

CANVAS_SIZE = 560
COLORS = {DRY: "white", SHALLOW: "#bfdbfe", MODERATE: "#60a5fa",
          DEEP: "#1d4ed8", OBSTRUCTED: "black"}
EXPLORED, PATH, START, CENTER = "#ddd6fe", "#f59e0b", "#22c55e", "#ef4444"
NEXT_DEPTH = {DRY: SHALLOW, SHALLOW: MODERATE, MODERATE: DEEP, DEEP: DRY}


class Visualizer:
    def __init__(self, root):
        self.root = root
        self.job = None
        self.seed = 0
        self.size = tk.IntVar(value=20)
        self.scenario = tk.StringVar(value="partial")
        self.speed = tk.IntVar(value=2)
        self.build_widgets()
        self.new_map()

    def build_widgets(self):
        bar = ttk.Frame(self.root, padding=8)
        bar.pack()
        ttk.Label(bar, text="Size").pack(side="left")
        ttk.Combobox(bar, textvariable=self.size, values=[20, 50], width=4,
                     state="readonly").pack(side="left", padx=4)
        ttk.Label(bar, text="Flood").pack(side="left")
        ttk.Combobox(bar, textvariable=self.scenario, values=list(FLOOD_RATES),
                     width=11, state="readonly").pack(side="left", padx=4)
        ttk.Button(bar, text="New map", command=self.new_map).pack(side="left", padx=4)
        ttk.Button(bar, text="Run", command=self.run).pack(side="left", padx=4)
        ttk.Label(bar, text="Speed").pack(side="left", padx=(12, 0))
        tk.Scale(bar, variable=self.speed, from_=1, to=20,
                 orient="horizontal").pack(side="left")

        self.canvas = tk.Canvas(self.root, width=CANVAS_SIZE, height=CANVAS_SIZE,
                                highlightthickness=0)
        self.canvas.pack(padx=8)
        self.canvas.bind("<Button-1>", self.change_depth)
        self.status = ttk.Label(self.root, padding=6)
        self.status.pack()
        ttk.Label(self.root,
                  text="Click a cell to cycle: dry, shallow, moderate, deep. "
                       "Green is the start, red are evacuation centers.",
                  padding=(0, 0, 0, 8)).pack()

    def new_map(self):
        self.seed += 1
        self.grid, self.start, self.centers = create_map(
            self.size.get(), self.scenario.get(), self.seed)
        self.draw_map()

    def draw_map(self):
        if self.job:
            self.root.after_cancel(self.job)
            self.job = None
        size = len(self.grid)
        self.cell_size = CANVAS_SIZE / size
        self.canvas.delete("all")
        self.status.config(text="Ready")
        self.cells = {}
        for row in range(size):
            for col in range(size):
                x, y = col * self.cell_size, row * self.cell_size
                color = COLORS[self.grid[row][col]]
                if (row, col) == self.start:
                    color = START
                elif (row, col) in self.centers:
                    color = CENTER
                self.cells[(row, col)] = self.canvas.create_rectangle(
                    x, y, x + self.cell_size, y + self.cell_size,
                    fill=color, outline="#d1d5db")

    def change_depth(self, event):
        cell = (int(event.y // self.cell_size), int(event.x // self.cell_size))
        if cell == self.start or cell in self.centers or cell not in self.cells:
            return
        row, col = cell
        if self.grid[row][col] == OBSTRUCTED:
            return
        self.grid[row][col] = NEXT_DEPTH[self.grid[row][col]]
        self.draw_map()

    def paint_explored(self, cell):
        row, col = cell
        # Flooded cells keep their color so the depth stays visible
        if cell != self.start and cell not in self.centers and self.grid[row][col] == DRY:
            self.canvas.itemconfig(self.cells[cell], fill=EXPLORED)

    def draw_path(self):
        points = []
        for row, col in self.path:
            points += [(col + 0.5) * self.cell_size, (row + 0.5) * self.cell_size]
        if len(self.path) > 1:
            self.canvas.create_line(*points, fill=PATH, width=self.cell_size / 3)

    def run(self):
        self.draw_map()
        self.visited = []
        self.path, _ = astar(self.grid, self.start, self.centers, self.visited)
        self.shown = 0
        self.animate()

    def animate(self):
        end = min(self.shown + self.speed.get(), len(self.visited))
        for cell in self.visited[self.shown:end]:
            self.paint_explored(cell)
        self.shown = end
        text = f"Expanded nodes: {end}"

        if end < len(self.visited):
            self.job = self.root.after(30, self.animate)
        elif self.path:
            self.draw_path()
            text += (f"   |   Path length: {len(self.path) - 1}"
                     f"   |   Route cost: {route_cost(self.grid, self.path)}")
        else:
            text += "   |   No available route"
        self.status.config(text=text)


if __name__ == "__main__":
    window = tk.Tk()
    window.title("EvacuAI: A* Evacuation Route")
    Visualizer(window)
    window.mainloop()