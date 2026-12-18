# EvacuAI

**Cost-Based Evacuation Route Planning Under Varying Flood Depths Using A* Search Algorithm**

An AI implementation research project for CSC 171 (Artificial Intelligence) at Mindanao State University–Iligan Institute of Technology.

## Project Overview

EvacuAI is an AI-based, flood-aware evacuation route planning system that utilizes the A* Search algorithm to determine the feasible evacuation route with the lowest accumulated traversal cost among multiple designated evacuation centers.

The system utilizes simulated grid environments with varying floodwater depths, traversal costs, and physical obstructions.

## Assigned Traversal Costs

| Cell Type | Traversal Cost |
|---|---|
| Dry | 1 |
| Shallow Flood | 3 |
| Moderate Flood | 6 |
| Deep Flood | Non-traversable |
| Obstructed | Non-traversable |

## Project Files

| File | Description |
|---|---|
| `astar.py` | A* Search algorithm implementation |
| `simulation.py` | Simulated grid environment generation |
| `experiment.py` | Automated experimental trials |
| `visualizer.py` | Interactive grid visualization |
| `evacuai.py` | EvacuAI program |
| `summary_astar.csv` | Summary of experimental results |

## Requirements

- Python 3
- Tkinter for the interactive visualization

## How to Run

To launch the interactive simulation:

```bash
py visualizer.py
```

To conduct the computational experiments:

```bash
py experiment.py
```

## Experimental Setup

The study conducted 480 experimental trials using four grid sizes:

- 10 × 10
- 20 × 20
- 50 × 50
- 100 × 100

Each grid size was tested under four flood scenarios: no flooding, partial flooding, extensive flooding, and unreachable evacuation centers.

## Dataset

The study does not utilize an external dataset. Grid environments are procedurally generated for the computational experiments. The summarized experimental results are provided in `summary_astar.csv`.

## Limitations

The system is limited to simulated grid environments. It does not incorporate actual geographical maps, real-time flood monitoring, or flood prediction. The assigned traversal costs are simulation assumptions and do not represent validated real-world safety conditions.

## Author

Pauline N. Fernan  
Department of Computer Science  
MSU-IIT  
CSC 171 – Artificial Intelligence
