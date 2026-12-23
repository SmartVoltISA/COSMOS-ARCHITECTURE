# Ω-LIGHT-02 — Scalar wave frequency, phase, and source geometry sweep

## Purpose
Screen how frequency relationships, phase arrangements, and source placement affect temporal recurrence and spatial distribution in a driven scalar wave field. This is not a Maxwell electromagnetic model.

## Design
- Spatial dimensions: 2D and 3D. The field evolves in discrete time; 3D+time is the spacetime history, not a fourth spatial dimension.
- Grid: 40×40 in 2D; 20×20×20 in 3D; periodic boundaries.
- Four driven point sources.
- Scalar damped wave update with c=0.52, dt=0.16, damping=0.035, source amplitude=0.012, 600 steps.
- Frequency families: same [0.045×4]; harmonic [0.025,0.05,0.075,0.10]; incommensurate [0.037,0.053,0.071,0.089].
- Phase families: aligned; quarter-cycle spread [0, π/2, π, 3π/2]; random fixed phases.
- Source layouts: clustered and distributed.
- 8 replicates per cell; 2×3×3×2×8 = 288 runs.

## Metrics
- Mean field energy.
- Energy coefficient of variation over the sampled second half.
- Spatial-field correlation at lags 5, 25 and 50 simulation steps.
- Coefficient of variation of the time-averaged RMS spatial amplitude.
- Share of RMS energy in the top 10% of spatial cells.

## Reproducibility
The saved model was run twice in separate processes. Raw results, summary, and both ranking CSV files were byte-identical.
- Model SHA-256: 1a25094ffff56ae2c6ea66a7b4311b1cbdac57f6f31fe96311b2cdbb46dfb42d
- Raw results SHA-256: 37830d832780dbc0a92ae6be1815c21a4de482ef25e7b04a995e7bee48a67118
- Summary SHA-256: eb4d173ce6427e5ce0fbc0ee2cf983389ca073db048ec95a4dfcd58968c0685a
- 2D ranking SHA-256: 457a27b87dce049cf0ad292af22ddaa69cf75100f5e1988d76c90b01be1014d7
- 3D ranking SHA-256: a43697508efdcb9bbae095d005d6e29949775de91e49f222f3b123d01bfacb94

## Limitations
This is a scalar toy model, not a Maxwell electromagnetic simulation. Periodic boundaries remove physical edges and reflections. Grid sizes differ between 2D and 3D, so absolute mean energies should not be compared directly across dimensions. Time-lag correlations depend on oscillation phase: negative correlation can indicate field inversion, not necessarily instability. The exploratory balance score in the ranking files is not a validated physical objective. Eight replicates per cell is a screening design, not a confirmatory study.
