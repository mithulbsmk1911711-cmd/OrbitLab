# OrbitLab — Planetary Motion Simulator

A Python-based 2D planetary motion simulator that uses Newtonian gravity to calculate planetary trajectories and compare numerical integration methods.

## Features

- Models gravitational interactions between multiple bodies.
- Supports Euler and Velocity Verlet integration.
- Records planetary positions over time.
- Visualizes orbital trajectories through Matplotlib animation.
- Calculates kinetic, potential and total energy.
- Compares energy drift between integration methods.
- Detects collisions using body radii.
- Validates simulation parameters and vector inputs.
- Exports simulation results through the project's CSV exporter.

## Technologies

- Python
- Matplotlib
- pytest


```

## Installation

Install the required packages:

```bash
pip install matplotlib pytest
```

## Run the Simulation

From the project root:

```bash
python -m src.visualization.orbit_plot
```

## Run the Energy Experiment

```bash
python energy_experiment.py
```

## Run Tests

```bash
python -m pytest -v
```

Latest test result: **6 passed**.

## Energy Comparison

Experiment configuration:
- Bodies: Sun, Earth and Mars.
- Simulation duration: 7 days.
- Time step: 1 hour.

| Integration method | Energy drift |
|---|---:|
| Euler | 0.01642917% |
| Velocity Verlet | 0.0000001085% |

In this experiment, Velocity Verlet demonstrated substantially better energy conservation than Euler.

## Limitations

- Uses a 2D simulation rather than a full 3D solar system.
- Uses an idealized Newtonian gravity model.
- Collision detection checks body overlap at discrete simulation steps; collisions between steps may be missed.
- Collisions stop the simulation rather than modelling physical impacts.
- Initial conditions are simplified and are not intended to reproduce precise astronomical ephemerides.

## Project Goal

OrbitLab was built to explore gravitational modelling, numerical integration, software testing, scientific visualization and the practical differences between numerical simulation methods.