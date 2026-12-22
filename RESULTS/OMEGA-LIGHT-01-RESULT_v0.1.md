# Ω-LIGHT-01 — Result v0.1

## Status
**PARTIAL SUPPORT** for the narrow claim that coherent multi-frequency forcing produces temporally persistent and spatially structured fields relative to phase-scrambled and stochastic controls in this model. **NOT SUPPORTED** for the stronger claim that multiple frequencies outperform a coherent single-frequency source in temporal persistence.

## Main results
Mean snapshot persistence (Pearson correlation between consecutive snapshots):

| Spatial dimension | Single frequency | Multifrequency | Phase scramble | Stochastic source |
|---|---:|---:|---:|---:|
| 2D | 0.9140 | 0.8152 | 0.4517 | 0.4492 |
| 3D | 0.9078 | 0.7764 | -0.2316 | -0.2251 |

Paired differences in persistence, multifrequency minus control (95% bootstrap CI):
- 2D vs stochastic: +0.3660 [0.3432, 0.3886].
- 2D vs phase scramble: +0.3635 [0.3339, 0.3937].
- 2D vs single frequency: −0.0988 [−0.1020, −0.0955].
- 3D vs stochastic: +1.0015 [0.9857, 1.0169].
- 3D vs phase scramble: +1.0080 [0.9902, 1.0252].
- 3D vs single frequency: −0.1314 [−0.1351, −0.1275].

Spatial concentration:
- 2D RMS CV: single 0.4145; multi 0.2445. Top-decile energy share: single 0.2901; multi 0.2149.
- 3D RMS CV: single 0.5517; multi 0.4311. Top-decile energy share: single 0.3966; multi 0.3576.

## Interpretation
1. Coherent periodic forcing preserves a more persistent field pattern than phase-scrambled or stochastic forcing.
2. A single coherent frequency is more persistent than the tested multifrequency combination.
3. Multifrequency forcing is less spatially concentrated than single-frequency forcing in this setup. This is consistent with broader spatial distribution, not proof of superior organization.
4. The same qualitative ordering appears in both 2D and 3D. The 3+1 spacetime case is the 3D field tracked through time; it is not an independent fourth spatial dimension.

## Decision
Keep Ω-Light as a viable experimental direction, but do not claim that a broad spectrum is intrinsically better. Next isolate frequency ratios, relative phase, source placement, boundary conditions and damping. Add vector electromagnetic fields and dynamic boundaries only after the scalar-wave baseline is stable.

## Caveats
The model is a scalar damped wave equation on periodic lattices, not a physical Maxwell solver. Grid sizes differ between 2D and 3D; absolute energy values are not compared across dimensions. Only one parameter regime is tested. No autonomous boundary formation, memory, nonlinear medium, polarization or self-repair is modeled.
