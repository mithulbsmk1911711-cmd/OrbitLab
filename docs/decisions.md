# Engineering Decisions

## Decision 1: Separate Physics and Visualization

Reason:
Physics should calculate planetary movement.
Visualization should display the calculated data.

Benefit:
We can change the graphing library without
rewriting the physics calculations.