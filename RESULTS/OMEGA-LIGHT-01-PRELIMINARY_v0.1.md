# Ω-Light 01 — Preliminary computational results

**Date:** 2026-12-23  
**Status:** REQUIRES_REPLICATION / TOY-MODEL RESULT  
**Code:** \`MODELS/omega_light_01.py\`  
**Protocol:** \`EXPERIMENTS/OMEGA-LIGHT-01/PROTOCOL_v0.1.md\`

## 1. Executive result

The reproducible toy tests confirm a precise mathematical point:

> A zero mode can persist under substantial changes to a graph's positive undirected couplings when the interaction operator retains global-shift symmetry. Breaking that symmetry by pinning a node lifts the zero mode.

A scalar wave on a regular periodic lattice propagates with a low-wavenumber dispersion approximately linear in \(k\).

These are established properties of the chosen graph-Laplacian and lattice-wave models. They do **not** establish that the zero mode is light, a photon, or an electromagnetic field.

## 2. Executed results

The script was executed with NumPy using deterministic seed 20261223.

### Test A — graph zero mode

| Condition | Minimum eigenvalue |
|---|---:|
| 256-node weighted periodic graph | \(8.9566\times10^{-16}\) |
| Same graph after node permutation | \(-3.4835\times10^{-16}\) |
| After adding 80 positive undirected edges | \(8.0709\times10^{-16}\) |
| After pinning one node with \(\kappa=0.02\) | \(7.4263\times10^{-5}\) |

Values near zero at machine precision are numerical representations of the exact graph-Laplacian zero eigenvalue. The small positive eigenvalue after pinning is consistent with symmetry breaking.

**Interpretation:** the zero mode is protected by the row-sum-zero/global-shift structure of this operator. This is a mathematical invariant of the model, not a new physical discovery.

### Test B — scalar lattice wave

Parameters:
- lattice nodes: 256;
- periodic boundary;
- time step: 0.1;
- integration steps: 2,000;
- initial condition: localized Gaussian displacement, zero mean;
- integrator: velocity-Verlet.

| Metric | Result |
|---|---:|
| Initial discrete energy | 0.10991739973008052 |
| Final discrete energy | 0.10990475048208420 |
| Relative energy drift | \(-1.1508\times10^{-4}\) |
| Fitted low-\(k\) dispersion slope | 0.9978344 |
| Continuum-limit target in model units | 1.0 |

The wave model propagates a scalar disturbance. The finite lattice has a nonlinear dispersion away from small \(k\), as expected from \(\omega(k)=2|\sin(k/2)|\).

The energy drift is small but nonzero. It is a numerical integration error, not exact conservation by the discrete time integrator.

### Test C — three-state algebraic matrix

For \(m=0.7\):

\[
\operatorname{eig}(M)=(-0.7,0,+0.7).
\]

After adding a diagonal perturbation \(\delta=0.1\) to the nominal zero state:

\[
\operatorname{eig}(M_\delta)=(-0.7,0.1,+0.7).
\]

**Interpretation:** the zero eigenvalue in this matrix is not protected against arbitrary perturbation. This construction alone does not explain why a physical massless mode would remain massless.

## 3. What is supported

- The graph Laplacian has a uniform zero mode when its rows sum to zero.
- Positive undirected edge-weight changes preserve that property.
- Relabeling nodes preserves the spectrum.
- A pinning term breaks the global-shift symmetry and lifts the zero eigenvalue.
- The regular one-dimensional lattice supports a scalar propagating wave with approximately linear low-\(k\) dispersion.

## 4. What remains unresolved

- Whether the Ω operators and horizon/active-medium geometry uniquely imply the required symmetry.
- Whether the relevant zero mode can be protected by a physically meaningful symmetry rather than by the selected graph construction.
- Whether a three-dimensional gauge field with two transverse polarizations can be derived.
- Whether Maxwell's equations or an equivalent gauge-invariant theory emerge.
- Whether the user's broader proposition "everything emits light" can be given a precise operational definition and tested without conflating electromagnetic radiation, thermal emission, and general information/energy transfer.

## 5. Correction to earlier conversational statements

Earlier discussion quoted a graph-pinning eigenvalue and an energy-conservation figure that were not accompanied by a saved executable protocol. Those numbers are superseded by the reproducible script and values in this report.

In particular:
- the pinned-graph eigenvalue in this run is \(7.4263\times10^{-5}\), not the earlier conversational value;
- the scalar-wave relative energy drift is approximately \(-1.1508\times10^{-4}\), not machine-precision exact conservation.

This correction is intentional. Historical conversational claims remain part of the discussion record but are not treated as validated results.

## 6. Epistemic conclusion

**Result state: SUPPORTED within the toy model; physical interpretation UNRESOLVED.**

The experiment demonstrates a mechanism for zero-mode persistence under symmetry-preserving structural transformations. It does not derive light or validate Ω as a physical theory.

## 7. Next experiment

Proceed to a three-dimensional gauge-field construction:
1. define degrees of freedom and constraints;
2. derive gauge symmetry from explicit transformations;
3. isolate transverse modes;
4. test two independent polarizations;
5. derive the dispersion relation;
6. compare against Maxwell theory;
7. include symmetry-breaking and random-structure negative controls.

Do not label the result "photon" unless the required physical properties are independently demonstrated.
