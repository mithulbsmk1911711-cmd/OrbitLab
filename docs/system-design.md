# OrbitLab System Design

## Objective
Build a planetary motion simulator using
Newtonian gravity.

## Main Components
1. Physics Engine
2. Simulation Engine
3. Visualization
4. Testing and Analysis
# OrbitLab — Planetary Motion Simulator

**Week:** Week 2 (December 6–11, 2026)

**One-line goal:** Build a Python application that simulates how planets move around the Sun using gravitational calculations.

## 1. Requirements

### Must do

- Store information about planets, including mass, position and velocity.
- Calculate the gravitational force and acceleration between planets.
- Calculate how planets move over time.
- Compare Euler and Velocity Verlet methods.
- Display orbital paths and analyse changes in energy.

### Will NOT do (out of scope)

- Simulate the entire solar system with every known object.
- Build a 3D solar system.
- Use live space data from external APIs in the first version.

## 2. Data Flow

### Input

Planet information provided through Python configuration:

- Planet name
- Mass
- Initial position
- Initial velocity
- Time step
- Simulation duration
- Calculation method

### Processing

1. Read the planet information.
2. Calculate gravitational acceleration.
3. Update velocity and position.
4. Repeat the calculation over time.
5. Record the positions and calculate energy.

### Storage

- Keep current planet information in memory while the simulation runs.
- Save simulation results as CSV files inside the `results/` folder.

### Output

- Orbital path charts.
- CSV files containing calculated positions and velocities.
- Energy analysis to compare calculation methods.

### Data Flow

Input (planet information)
→ Calculate gravity
→ Update velocity and position
→ Repeat simulation
→ Save results
→ Generate charts and energy analysis

## 3. Failure Modes

**Bad or missing data:**

- Check whether mass, position and velocity are valid.
- Reject missing or invalid values with a clear error message.

**Empty input or very long simulation:**

- Do not start if there are no planets.
- Avoid saving unlimited results without considering memory and storage.

**API down or slow:**

- Not applicable to the first version because OrbitLab will work offline without an external API.

**Wrong user input:**

- Reject negative mass and zero or negative time steps.
- Check that the simulation duration is valid.
- Handle two bodies at the same position safely to avoid division by zero.

## 4. Scale Question

If OrbitLab handled 1,000 times more simulation data:

**What breaks first?**

- Calculating gravity for many bodies becomes slower.
- Storing every calculation can use a lot of memory and disk space.
- Generating charts from huge datasets may become slower.

**What would I change?**

- Improve the way gravitational calculations are performed.
- Save selected results instead of every single time step when appropriate.
- Use more efficient data structures and processing methods.
- Measure performance before deciding what to optimise.

## 5. One Trade-off

**Option A: Euler**

- Simple to understand and implement.
- Can produce significant energy errors in long orbital simulations.

**Option B: Velocity Verlet**

- Requires more calculation steps.
- Usually provides better energy behaviour for orbital simulations.

**I chose:** Velocity Verlet as the main method, while keeping Euler for comparison.

**Because:** I want to study how different calculation methods affect orbital stability and energy conservation.

## 6. Done Checklist

- [ ] I can explain every function aloud without looking at the code.
- [ ] I tested at least three failure cases from Section 3.
- [ ] I know which parts of the code I did not understand, and I studied them.
- [ ] I compared Euler and Velocity Verlet.
- [ ] I checked whether the simulation results are scientifically reasonable.
- [ ] README written and updated.
- [ ] Project uploaded to GitHub.
