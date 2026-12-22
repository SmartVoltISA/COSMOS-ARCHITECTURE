# OMEGA-TOPOLOGY-01 — Result

**Status:** SUPPORTED (for the narrow discrete mathematical claim); physical interpretation UNRESOLVED.  
**Protocol:** OMEGA-TOPOLOGY-01 / v0.1  
**Code:** `MODELS/omega_topology_01.py`  
**Base seed:** 20261223

## Observed results

The saved Python program was executed in the analysis environment with NumPy. It tested four periodic cubical three-tori.

| N | Vertices | Edges | Faces | max |d₁d₀| | max gauge-field error | max x-cycle holonomy error | b₁ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 8 | 24 | 24 | 0 | 8.88×10⁻¹⁶ | 3.33×10⁻¹⁶ | 3 |
| 3 | 27 | 81 | 81 | 0 | 8.88×10⁻¹⁶ | 6.66×10⁻¹⁶ | 3 |
| 4 | 64 | 192 | 192 | 0 | 8.88×10⁻¹⁶ | 8.88×10⁻¹⁶ | 3 |
| 5 | 125 | 375 | 375 | 0 | 1.78×10⁻¹⁵ | 8.88×10⁻¹⁶ | 3 |

The small nonzero invariance residuals are at floating-point roundoff scale.

## Negative control

One face-edge incidence coefficient was deliberately shifted by 0.125.

- `max |d₁_bad d₀|` became 0.125 in every lattice size.
- Gauge-field errors became nonzero: approximately 0.4637, 0.00487, 0.04537, and 0.17844 for N = 2, 3, 4, and 5 respectively.

The negative control breaks the structural identity and the invariance no longer holds. Its nonzero response is seed- and configuration-dependent; it is not a physical magnitude.

## Interpretation

**Confirmed:** In this discrete complex, adding a vertex gradient to an edge potential leaves the face field and closed x-cycle sums invariant, because the constructed incidence operators satisfy `d₁d₀ = 0`.

**Not confirmed:** That Ω independently generates gauge symmetry, that physical electromagnetism emerges from the proposed Ω principles, or that this construction explains photons or Maxwell dynamics.

The first Betti number estimate is 3 for all four periodic three-tori, consistent with the three independent non-contractible directions of the torus in this 0→1→2 portion of the complex.

## Next discriminating step

Do not repeat the same identity on more regular grids as if that were new evidence. Build a genuinely irregular cell complex (with explicit oriented incidence tables), verify whether the chain identity survives local changes in connectivity, and compare:
1. valid cell-complex rewiring that preserves boundary-of-boundary;
2. graph rewiring without compatible 2-cells;
3. broken-incidence controls.

Only after this structural comparison should we ask whether Ω's whole/parts/boundary/transition operators can motivate or constrain the required incidence relations.


---

## v0.2 — Irregular subcomplex extension (2026-12-23)

**Companion code:** `MODELS/omega_topology_irregular_01.py`  
**Execution:** Python 3 + NumPy, run in the analysis environment.

### Main irregular realization

A seeded subset retained 39 of 64 cubes and produced 117 vertices, 260 edges, and 184 faces.

| Metric | Result |
|---|---:|
| L1(∂₁∂₂) | 0 |
| Maximum |F′−F| | 8.881784197001252×10⁻¹⁶ |
| rank(∂₁) | 116 |
| rank(∂₂) | 144 |
| b₀ | 1 |
| b₁ | 0 |

### Replication and negative control

Across 20 additional irregular selections (33–46 retained cubes), every L1(∂₁∂₂) was 0; the largest gauge error was 1.7763568394002505×10⁻¹⁵.

After reversing one face-edge incidence sign, L1(∂₁∂₂) became 4 and the gauge error became 0.33954713748255694.

### Interpretation

Irregular geometry/connectivity does not by itself destroy the identity when the selected cells are assembled into a compatible cubical complex. The invariant is guaranteed by the compatible incidence construction. This is not evidence that arbitrary graphs have gauge invariance, nor that Ω has derived the incidence hierarchy. Physical interpretation remains unresolved.
