# Ω-LIGHT-01 — Wave interaction across 2D, 3D and 3+1 spacetime

## Question
Do multiple frequency channels create more persistent or more spatially distributed wave structures than single-frequency, phase-scrambled, and stochastic controls?

## Dimensional interpretation
- 2D: two spatial coordinates, evolved over time.
- 3D: three spatial coordinates, evolved over time.
- 4D: represented as 3+1 spacetime: the 3D spatial field plus its time coordinate. The simulation stores a sequence of 3D slices, i.e. a sampled 4D spacetime field. This is not a fourth spatial dimension.
A separate 4-spatial-dimension experiment would require a distinct model and is not included here.

## Model and protocol
- Scalar damped wave equation on periodic lattices, explicit finite differences.
- 2D grid: 40×40; 3D grid: 20×20×20.
- Four point sources in both dimensions; equal source count and amplitude.
- 700 time steps, 30 seeds per dimension, 4 conditions: 240 runs total.
- Conditions: all four sources at one frequency; four different frequencies; phase randomized independently each time step; source-local stochastic forcing.
- Same nominal wave speed, time step, damping and source amplitude within this model.
- Snapshot persistence is the mean Pearson correlation between consecutive sampled field snapshots (snapshots every 10 steps during the second half).
- RMS coefficient of variation and top-decile energy share describe spatial concentration.

## Results and reproducibility
Saved script: MODELS/omega_light_01.py
Result data: EXPERIMENTS/OMEGA-LIGHT-01/
Report: RESULTS/OMEGA-LIGHT-01-RESULT_v0.1.md
Script SHA-256: 99213312707ef98b4190e0e07455f4bfb91637a3e245a61688d877b003df5698
Results CSV SHA-256: 62024fce8b18a34715f26c2b758e931a63f0fe4d9556285d632dc989012020ed
Summary CSV SHA-256: fed3c876939457e96008288c1a533bc9217174f22031ab51cfee2921d1969c3c
Paired CSV SHA-256: c4733276d89679691683c12a14d3408d706c07f7f4e90037c29f88932e37de56
The saved script was run twice as separate processes; all three output CSV hashes matched exactly.

## Limitations
This is a scalar-wave toy model, not a Maxwell electromagnetic simulation. Periodic boundaries, point sources, fixed damping, fixed grid resolutions and a single parameter regime limit interpretation. The 2D and 3D energy magnitudes are not directly comparable because grid size and geometry differ. This run does not model dynamic horizons, material media, polarization, vector fields, spectral dispersion or nonlinear interactions. It does not establish spontaneous self-organization.
