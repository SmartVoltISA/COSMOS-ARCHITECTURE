# OMEGA-TOPOLOGY-01 — Discrete gauge-like invariance

**Status:** executed toy-model test; mathematical identity confirmed within the specified construction.  
**Version:** 0.1  
**Seed:** 20261223 (per lattice case, generator seed is base seed + N)

## Question

Can a discrete relation structure preserve a face-level field under a node-based transformation of an edge potential?

This is deliberately narrower than asking whether Ω derives electromagnetism. It tests a known chain-complex construction and identifies exactly where the invariance enters.

## Model

Use a periodic cubical three-torus of size N×N×N.

- 0-cochains: scalar values χ on vertices.
- 1-cochains: edge potentials A on positively oriented edges.
- 2-cochains: face field values F.
- d₀: oriented vertex-to-edge incidence (discrete gradient).
- d₁: oriented edge-to-face incidence (discrete curl).

Definitions:

`A' = A + d_0 χ`

`F = d_1 A`

The predicted invariance is:

`F' = d₁A' = d₁A + d₁d₀χ = F`

provided `d₁d₀ = 0`. This is the chain/cochain boundary-of-boundary identity. It is an input structural property of the incidence construction, not a result derived from Ω.

## Tests

1. Construct periodic cubical complexes for N = 2, 3, 4, 5.
2. Generate seeded random χ and A.
3. Measure max absolute `d₁d₀`.
4. Measure max absolute difference between F and F' after the gauge-like transformation.
5. Measure the change in non-contractible x-cycle sums (holonomy).
6. Compute ranks of d₀ and d₁ and the first Betti number estimate `b₁ = E - rank(d₁) - rank(d₀)`.
7. Negative control: perturb one face-edge incidence coefficient by 0.125, breaking the chain identity, then repeat the invariance check.

## Reproduction

Requires Python 3 and NumPy:

```bash
python MODELS/omega_topology_01.py
python MODELS/omega_topology_01.py --sizes 3 4 6 --seed 17
```

The program prints machine-readable JSON. No external datasets are used.

## Limits

- The model is a periodic cubical 3-torus, not a physical spacetime.
- The transformation law and incidence operators are explicitly constructed.
- No electromagnetic constitutive law, dynamics, charge/current coupling, photon, or empirical prediction is derived.
- Numerical invariance is expected from the exact algebraic identity; floating-point residuals are not evidence of a new physical effect.
- The negative control is an intentionally corrupted incidence matrix, not a realistic physical defect model.


---

## v0.2 extension — irregular cubical subcomplex (2026-12-23)

A new companion model, `MODELS/omega_topology_irregular_01.py`, tests an irregular complex rather than another periodic torus.

- Universe: 4×4×4 = 64 unit cubes.
- Fixed seed: 20261223; each cube retained when its seeded random draw exceeds 0.35.
- The selected cubes are closed under faces, edges, and vertices; oriented boundary maps are constructed from this closure.
- Primary identity: ∂₁∂₂ = 0; equivalent cochain identity d₁d₀ = 0.
- Gauge-like transformation: A′ = A + d₀χ; compare d₁A′ with d₁A.
- Replication: 20 irregular selections, seeds 9000–9019; signal seeds 12000–12019.
- Negative control: reverse one face-edge incidence sign.

This is a valid-cell-complex test, not arbitrary graph rewiring. The construction deliberately preserves compatible cell boundaries.
