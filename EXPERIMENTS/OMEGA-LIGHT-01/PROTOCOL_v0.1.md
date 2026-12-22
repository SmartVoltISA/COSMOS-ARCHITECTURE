# Ω-Light 01 — Zero-mode persistence and propagation

**Date:** 2026-12-23  
**Status:** PRELIMINARY COMPUTATIONAL TEST / NOT A PHYSICAL LIGHT MODEL  
**Model code:** \`MODELS/omega_light_01.py\`  
**Reproducibility:** Python 3.10+ and NumPy; deterministic seed 20261223.

## 1. Research question

Can a zero-frequency collective mode remain present under structural transformations because of a symmetry of the interaction operator, and can a related wave mode propagate?

This is a narrower and more testable question than the claim that all systems emit electromagnetic light.

## 2. Ω interpretation under test

The current conceptual mapping is:

- \`−\`: distinguish components/states;
- \`0\`: boundary or admissibility condition;
- \`+\`: assemble interactions;
- \`T\`: evolve the state;
- inner/outer horizons: internal and external organizational boundaries;
- active medium: interaction region between horizons.

This mapping is a proposed interpretation. The toy model below operationalizes only interaction, global symmetry, and propagation. It does not yet derive the two horizons or active medium from first principles.

## 3. Mathematical model

For a weighted undirected graph with adjacency matrix \(A\) and degree matrix \(D\), define the graph Laplacian:

\[
L = D-A.
\]

Every row of \(L\) sums to zero, so:

\[
L\mathbf{1}=0.
\]

This gives a zero eigenvalue associated with a uniform displacement of all nodes. It is a consequence of the graph-Laplacian construction and its global-shift symmetry, not evidence by itself for a photon or physical vacuum.

For a scalar wave on a regular one-dimensional periodic lattice:

\[
\ddot u=-Lu.
\]

The lattice dispersion for unit spacing and coupling is:

\[
\omega(k)=2|\sin(k/2)|,
\]

which is approximately linear at small \(k\).

A separate three-state matrix is used only as an algebraic illustration:

\[
M=\begin{pmatrix}
0&0&0\\
0&0&m\\
0&m&0
\end{pmatrix}.
\]

Its eigenvalues are \((-m,0,+m)\). The zero eigenvalue is present by construction; a diagonal perturbation of the first state tests its sensitivity.

## 4. Tests

### A — Structural invariance of the graph zero mode

1. Build a connected 256-node periodic graph with positive nonuniform edge weights.
2. Permute node labels.
3. Add 80 positive-weight edges.
4. Add a pinning term \(\kappa=0.02\) to one node.

Expected mathematical control:
- relabeling and additional undirected positive edges preserve the row-sum-zero property;
- pinning one node breaks global-shift symmetry and should lift the zero eigenvalue.

### B — Wave propagation and numerical energy

1. Build a regular 256-node periodic lattice.
2. Initialize a localized Gaussian displacement with zero mean and zero initial velocity.
3. Integrate \(\ddot u=-Lu\) for 2,000 velocity-Verlet steps with \(\Delta t=0.1\).
4. Measure the relative change in discrete energy.
5. Fit the low-\(k\) slope of the exact lattice dispersion.

This tests a scalar lattice wave only. It is not a three-dimensional electromagnetic simulation.

### C — Algebraic zero-mode perturbation

1. Compute eigenvalues of \(M\) at \(m=0.7\).
2. Add \(\delta=0.1\) to the zero-state diagonal.
3. Check whether the zero eigenvalue remains.

This is a sensitivity control, not a symmetry-protected massless-particle derivation.

## 5. Negative controls and falsifiers

- If the unpinned connected graph does not have a numerical zero eigenvalue within floating-point tolerance, inspect construction and implementation.
- If node relabeling changes the spectrum beyond numerical tolerance, the implementation is wrong.
- If positive undirected edges lift the graph's uniform zero mode, inspect whether the Laplacian was constructed consistently.
- If pinning fails to lift the zero mode, inspect the pinning implementation.
- If wave energy drifts materially under a smaller time step, the integration result is not numerically reliable.
- If a proposed physical interpretation requires a zero mode to survive arbitrary symmetry-breaking perturbations, this toy model does not support that claim.

## 6. Scope exclusions

This protocol does not test or establish:
- photons or electromagnetic radiation;
- Maxwell's equations;
- U(1) gauge symmetry;
- two transverse photon polarizations;
- Lorentz invariance in a continuum physical theory;
- thermal radiation from arbitrary matter;
- a universal law that every system emits light;
- cosmological expansion or quantum field theory.

## 7. Next required stage

To make contact with electromagnetism, construct a three-dimensional field model with gauge constraints and two transverse propagating degrees of freedom, then compare it against Maxwell theory. The zero mode must be derived from a specified symmetry and boundary structure, not inserted by hand.
