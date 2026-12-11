## Experiment: Euler vs Velocity Verlet

**Duration:** 7 simulated days  
**Time step:** 3,600 seconds  
**Bodies:** Sun, Earth and Mars

### Objective
Compare the energy conservation behaviour of Euler and Velocity Verlet integration methods.

### Results

| Method | Energy drift |
|---|---:|
| Euler | 0.01642917% |
| Velocity Verlet | 0.0000001085% |

### Observation
Velocity Verlet produced substantially lower energy drift than Euler during this experiment.

Its measured energy drift was approximately 151,000 times smaller.

### Conclusion
Velocity Verlet is selected as the primary integration method for OrbitLab because it demonstrated much better energy conservation in this experiment. Euler remains available as a comparison method.

**Limitation:** This experiment covers only seven simulated days. Longer simulations and additional validation are needed before making claims about long-term accuracy.