# Ω-Topology 04 — Temporal-order surrogate control

**Date:** 2026-12-23  
**Status:** SUPPORTED for temporal-order effect on edge selection in this controlled replay; Ω derivation NOT ESTABLISHED.

## Question
Does temporal order contain information beyond the marginal frequency with which each agent visits each node?

## Design
Three paired arms, 20 seeds (5000–5019), each with 40 nodes, 12 walkers, and 1,200 transitions:
1. **Ordered:** local edge candidates are scored from original recent walker histories.
2. **Time-shuffled:** each walker's entire node sequence is independently permuted. This preserves that walker's exact histogram of visits to every node but destroys original temporal order.
3. **Random:** candidate edges are selected uniformly from absent edges.

## Important isolation control
Walker trajectories are generated once per seed on a permanent path and replayed in all arms. The exact original transitions reinforce the permanent path in all arms. The candidate-edge signal alone is shuffled in arm 2. New edges do not affect walker movement. This isolates temporal ordering in edge selection rather than allowing graph feedback to alter trajectories.

Each paired shuffled and random run is capped at exactly the number of successful edge additions in its ordered counterpart. All arms use the same decay, reinforcement, pruning threshold, and event duration.

## Parameters
- 40 nodes; initial path with 39 edges.
- 12 walkers; 1,200 transitions.
- History window: 5 previous transitions.
- Global decay: 0.015 per step.
- Reinforcement: 0.25 per observed traversal.
- Dynamic-edge pruning threshold: 0.12.
- Edge-add attempt interval: 5 steps.
- Seeds: 5000–5019.

## Metrics
Triangle count, fundamental cycle length at edge birth, graph cycle rank, dynamic-edge counts and lifetimes, connectivity, exact visit-histogram preservation, and matched creation counts.

## Interpretation limits
The shuffled traces are surrogate sequences, not physically valid random walks on the path. Their purpose is to preserve each agent's node-visit histogram while destroying order. Since new edges do not influence movement and reinforcement uses the same original path transitions, edge lifetime is not an outcome capable of distinguishing the order conditions in this design. No higher-order faces, chain complex, gauge symmetry, or physical law is derived.
