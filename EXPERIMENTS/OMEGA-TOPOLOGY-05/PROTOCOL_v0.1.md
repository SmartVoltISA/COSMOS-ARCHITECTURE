# Ω-Topology 05 — Coupled graph/agent dynamics and process-rate sweep

**Date:** 2026-12-23  
**Status:** SUPPORTED for the tested toy-model comparison; Ω derivation NOT ESTABLISHED.

## Research question
When agents move on a graph whose edge weights they change, does local interaction history produce more persistent and structured topology than random edge addition? How do reinforcement, decay, and the movement-to-structural-update ratio affect the outcome?

## Model
- 32 vertices, initially connected by a permanent path (31 edges; zero initial cycle rank).
- 8 random walkers.
- 500 structural ticks.
- Each structural tick contains 1, 2, or 4 movement rounds per walker.
- Movement is sampled from neighboring edges with probability proportional to current edge weight (floor 0.01).
- Every structural tick: all edge weights decay multiplicatively by (1 − δ); every traversed edge receives reinforcement α.
- New dynamic edges start at weight 0.5 and are removed when weight falls below 0.12.
- New-edge attempts occur every 5 structural ticks.
- Local rule: score absent node pairs co-occurring in the same agent's recent history window (lags 2–5) using 1/(lag−1); add a maximum-score pair with seeded tie-breaking. No target cycle length or graph-distance condition is imposed.

## Three experimental arms
1. **Local:** use the actual order of each agent's recent history.
2. **Time-shuffled:** shuffle the past entries within each agent's history window before candidate scoring, keep the current endpoint fixed. This preserves the multiset of visited nodes in each window while destroying its temporal order for the edge-selection decision.
3. **Random null:** select a missing vertex pair uniformly at random.

The local arm is first run to determine its feasible number of additions. The time-shuffled arm is run with that target; the final local and random runs are then matched to the number of additions actually achieved by the time-shuffled arm. Thus all three compared arms have exactly equal edge-creation counts within each paired seed/parameter cell.

## Parameter grid
- Reinforcement α ∈ {0.10, 0.25, 0.50}.
- Decay δ ∈ {0.005, 0.015, 0.030}.
- Movement rounds per structural tick ∈ {1, 2, 4}.
- Six seeds: 7300–7305.
- 27 parameter combinations; 162 paired seed/parameter cells; 486 final model runs (three arms per cell).

## Metrics
- Final triangle count and mean triangle count over snapshots.
- Graph cycle rank E−V+1 (the permanent path scaffold keeps the graph connected).
- Created, deleted, and surviving dynamic edges.
- Mean and median observed dynamic-edge lifetime. Surviving edges are right-censored at the end of the run; these are observed lifetimes, not Kaplan–Meier estimates.
- Mean length of the fundamental cycle closed at edge birth.
- Dynamic-edge persistence: mean Jaccard similarity between dynamic-edge sets at consecutive snapshots. The permanent scaffold is excluded.

## Interpretation safeguards
- The permanent path is a connectivity scaffold, not an emergent structure.
- The local mechanism explicitly uses temporal co-activation; it is not rule-free emergence.
- The shuffled control preserves the contents of each history window but not the temporal ordering used by the candidate scorer.
- More movement rounds per structural tick also mean more reinforcement opportunities per decay update. This is a rate-ratio manipulation, not an isolated change in physical time.
- The experiment tests a graph model, not physical spacetime, Maxwell theory, photons, or gauge symmetry.
