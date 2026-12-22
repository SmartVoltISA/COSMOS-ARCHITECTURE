# Ω-Light 02 — 3-D gauge-field reference test

**Date:** 2026-12-23  
**Status:** REFERENCE CONTROL EXECUTED / Ω DERIVATION NOT ESTABLISHED  
**Code:** `MODELS/maxwell_3d_reference_01.py`  
**Dependencies:** Python 3.10+, NumPy.

## 1. Purpose

Establish a numerical reference for the properties that a future Ω-derived light model must reproduce: two independent transverse polarizations, source-free propagation, Gauss constraints, and gauge invariance.

This is a test of standard Maxwell equations, not a derivation of them from Ω.

## 2. Equations

In units (c=epsilon_0=mu_0=1), with no charges or currents:

[
\partial_t \mathbf E = \nabla\times\mathbf B,
\qquad
\partial_t \mathbf B = -\nabla\times\mathbf E.
]

Constraints:

[
\nabla\cdot\mathbf E=0,
\qquad
\nabla\cdot\mathbf B=0.
]

For a wave vector along (x), transversality (\mathbf k\cdot\mathbf e=0) leaves two independent directions, (y) and (z).

Potential representation:

[
\mathbf E=-\partial_t\mathbf A-\nabla\phi.
]

Gauge transformation:

[
\mathbf A' = \mathbf A+\nabla\chi,
\qquad
\phi' = \phi-\partial_t\chi.
]

The electric field must remain invariant under this transformation.

## 3. Numerical setup

- Periodic cubic grid: (16^3).
- Domain length: (2\pi) in each direction.
- Fourier spectral derivatives.
- Classical fourth-order Runge-Kutta integration.
- Time step: 0.02.
- 500 steps; model time 10.
- Deterministic random seed for the gauge-invariance test: 20261223.
- One plane wave at wave number (k=(1,0,0)), tested independently for each transverse polarization.

## 4. Tests

A. Initialize (E_y) with matching (B_z); evolve and measure energy drift, divergence constraints, and phase projection.

B. Repeat independently with (E_z) and matching (-B_y).

C. Apply a random gauge transformation to (A) and (phi); calculate (E) before and after and measure maximum absolute difference.

## 5. Interpretation boundary

Passing this reference test means only that the numerical implementation reproduces selected properties of source-free Maxwell theory. It does not show that Ω generates Maxwell's equations, photons, gauge symmetry, or the speed of light.

## 6. Ω derivation gate — still open

A future Ω model must independently specify:
1. its degrees of freedom and update rules;
2. its boundary and gauge-like transformations;
3. why the relevant constraints arise rather than being imposed by hand;
4. why exactly two transverse propagating modes survive;
5. the dispersion relation and its continuum/rotational/Lorentz limits;
6. the conditions under which symmetry is broken;
7. predictions that differ from standard Maxwell theory and can be falsified.

Until those gates are met, Maxwell is the benchmark, not the output of Ω.
