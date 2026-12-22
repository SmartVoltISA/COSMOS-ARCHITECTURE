# Ω-Topology-08 — Protocol v0.1

**Status:** exploratory; protocol and result are being committed after execution, not independently preregistered. Confirmatory replication must freeze the protocol before running.

## Question
Can a system recover hidden functional relations from local observations, without being handed a source-target task table? Does the inferred organization generalize to tasks whose signals were withheld?

## Operational function
The graph has 30 vertices. Eight source-target pairs define the external evaluation tasks. A task succeeds if its shortest path is at most 7 edges. Six pairs are training tasks; two are held-out tasks. Held-out pairs are never exposed to the inference mechanism.

## Initial graph and dynamics
- Initial graph: 30-cycle plus 15 randomly selected additional edges (45 edges total).
- 220 ticks per run.
- At each tick, remove one uniformly random extant edge.
- No-repair arm adds no edge.
- Random arm adds one uniformly selected missing edge.
- Local arm uses six random walks (up to seven steps) and adds one missing co-visited pair at lags 2–4, scored by inverse lag.
- Inference arms add at most one missing edge per tick, selected from repeatedly observed endpoint associations.

## Observation and inference channel
Each of the six training tasks has a stable opaque event signature. At every tick, its source and destination endpoints independently emit the same signature alongside their local node identity. The controller receives these local observations but is not given the task table or semantic labels. When the same signature is observed at two distinct nodes, their unordered pair's association count increases. A candidate pair becomes eligible after at least two observations; the eligible pair with the highest count is selected for edge addition.

This is a deliberately specified information channel. It gives the system a way to associate two endpoint observations, so the experiment tests whether it can exploit correlated local signals—not whether it can discover task identity from no information.

## Experimental arms
1. **None:** edge failures only.
2. **Random:** random missing-edge addition.
3. **Local:** co-activation from random walks, with no task signatures.
4. **Inferred:** stable shared signatures on the six training tasks; infer endpoint pairs from repeated local observations.
5. **Shuffled negative control:** source observations retain their signatures, but destination signatures are randomly permuted at every tick, destroying stable source-destination association while preserving endpoint activity.

## Replication
- 30 paired seeds: 88000–88029.
- Five arms per seed.
- 150 runs total; 220 ticks per run.
- Same initial graph and task pairs for all arms within a seed.

## Metrics
Mean/final success over all eight tasks; mean/final success over the two held-out tasks; fraction of ticks with global connectivity; final component count; mean/final edge count; number of inferred-edge additions.

## Null hypotheses
- H0a: stable endpoint signatures do not produce better known-task performance than shuffled signatures.
- H0b: inference from training signals generalizes to held-out tasks.
- H0c: local co-activation or inferred task associations outperform random rewiring on total task success.

## Limits
The shared opaque signature is a side channel that links the two endpoints of each training task. The inference mechanism has no semantic understanding and does not infer an arbitrary objective. The held-out tasks have no signatures. This is a fixed-parameter toy graph model, not evidence for consciousness, general intelligence, or a physical law.
