# Ω-Topology 03 — Reinforcement, decay, and local co-activation

**Date:** 2026-12-23  
**Status:** SUPPORTED for this toy-model comparison; Ω derivation NOT ESTABLISHED.

## Hypothesis
A graph evolving through local signal use, reinforcement, decay, and local competition may develop a cycle structure different from a matched random edge-addition process, without explicitly selecting a desired cycle length.

## Preregistered model
- 40 nodes; initial graph is a path (39 edges, zero cycle rank).
- 12 random walkers; 1,200 discrete steps.
- Edge weights decay globally by 1.5% per step.
- Each traversed edge receives +0.25 reinforcement.
- Dynamic edges are removed when weight falls below 0.12. Initial path edges remain as a connected substrate.
- Every five steps, local candidates are node pairs co-occurring in the same walker's recent history at temporal lags 2–5, if not already connected. Candidate score is the sum of 1/(lag−1); one maximum-score candidate is selected, with seeded random tie-breaking. No graph-distance or target-cycle-size criterion is used.
- New dynamic edges begin at weight 0.5.
- Seeds 4000–4019.

## Matched random null
For each seed, a separate run uses the same node count, walker count, duration, reinforcement, decay, pruning, and initial tree. Edges are added uniformly among missing node pairs, with the exact same total number of edge-creation events as the corresponding local run. Random additions are spread across the 1,200 steps.

## Metrics
- Graph cycle rank E−V+1.
- Triangle count.
- Length of the fundamental cycle closed by each added edge (shortest pre-addition path + new edge).
- Dynamic-edge lifetime, including completed and right-censored surviving edges.
- Number of created, deleted, and surviving dynamic edges.
- Connectivity.

## Interpretation limits
This is a deliberately small graph-dynamics model. The local candidate rule is based on temporal co-activation, not a target cycle length, but it still introduces a specific temporal correlation rule. Cycle closure occurs because an added edge joins nodes already connected by a path. The model does not construct 2-cells, derive d₁d₀=0, establish gauge symmetry, or derive any physical theory. Results are parameter-specific and need sensitivity analysis.
