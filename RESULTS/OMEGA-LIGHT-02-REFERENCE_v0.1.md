# Ω-Light 02 — 3-D Maxwell reference results

**Date:** 2026-12-23  
**Status:** REFERENCE CONTROL PASSED / Ω DERIVATION NOT ESTABLISHED  
**Code:** `MODELS/maxwell_3d_reference_01.py`  
**Protocol:** `EXPERIMENTS/OMEGA-LIGHT-02/PROTOCOL_v0.1.md`

## 1. Results

The reference script was executed with NumPy on a (16^3) periodic grid.

| Metric | Polarization 1 | Polarization 2 |
|---|---:|---:|
| Mode | (E_y/B_z) | (E_z/-B_y) |
| Relative energy drift | (-4.4442\times10^{-10}) | (-4.4442\times10^{-10}) |
| Maximum (|\nabla\cdot E|) | 0 | 0 |
| Maximum (|\nabla\cdot B|) | 0 | 0 |
| Phase projection amplitude | 0.99999999978 | 0.99999999978 |

Gauge-transformation test:

[
\max |\mathbf E'-\mathbf E|=8.4377\times10^{-15}.
]

The residual is at floating-point roundoff scale for this computation.

## 2. What this supports

Within this numerical implementation of standard source-free Maxwell theory:
- two independent transverse polarizations propagate;
- the divergence constraints remain satisfied for the initialized transverse modes;
- the discrete energy drift is extremely small over the tested interval;
- the electric field is invariant under the tested gauge transformation to numerical precision.

## 3. What this does not support

It does not derive any of the above from Ω. The equations, field variables, constraints, and gauge transformation were explicitly supplied from Maxwell theory.

It does not establish:
- a new theory of light;
- a derivation of photons or their properties;
- emergence of gauge symmetry from Ω operators;
- emergence of two polarizations from the Ω horizons or active medium;
- a novel prediction beyond Maxwell theory.

## 4. Research decision

**Decision: retain as a reference benchmark.**

The next substantive task is not to tune this Maxwell solver. It is to build an Ω-native model with independently defined variables and update rules, then test whether the two transverse modes and gauge-like invariance emerge without being inserted.

If the Ω model only reproduces Maxwell after Maxwell's constraints are manually imposed, that is a mapping or re-expression, not a derivation.
