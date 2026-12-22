# Ω-Topology-07 — Protocol v0.1

**Status:** exploratory. Written alongside the first run, not independently preregistered. Confirmatory replication must freeze this protocol before execution.

## Question
Can a changing graph preserve a specified operational function while its topology changes? Is global connectivity necessary for that function?

## Function
Eight fixed source-target demand pairs on 24 vertices. A demand succeeds if a path exists with at most 7 edges. Task success is the fraction of demands meeting this criterion. Task efficiency is mean reciprocal shortest-path length; unreachable pairs contribute zero.

## Initial state and dynamics
- 24 vertices; initial cycle plus 12 randomly selected non-cycle edges (36 total).
- 180 ticks per run.
- One extant edge is selected uniformly and removed each tick.
- Rewiring arms add one edge per tick; no-rewiring adds none.
- Demand pairs are sampled once per seed and held identical across paired arms.

## Arms
1. None: edge removal only.
2. Random: add a uniformly sampled missing edge.
3. Local: six random walks of up to eight steps; add a missing pair co-visited at temporal lags 2–4, weighted by inverse lag.
4. Function-aware: evaluate missing edges against all eight known demands; maximize 100 times task success plus 5 times mean reciprocal path length; random tie-break.

The function-aware arm has privileged global knowledge of all demands. It is a controller benchmark, not autonomous emergence.

## Replication
12 paired seeds, 77000–77011; four arms per seed; 48 runs; 180 ticks per run. One fixed parameter point.

## Metrics
Mean/final task success; mean/final task efficiency; fraction of ticks with whole-graph connectivity; final edge count, component count, and cycle rank.

## Null hypotheses
H0a: local co-activation preserves task success no better than random rewiring.
H0b: function-aware rewiring does not improve task success over random rewiring.
H0c: preserving task success necessarily preserves global connectivity.

## Limits
Fixed externally specified tasks; global information in the function-aware controller; engineered local heuristic; one parameter point; 12 seeds. No physical-space or fundamental-law claim follows.
