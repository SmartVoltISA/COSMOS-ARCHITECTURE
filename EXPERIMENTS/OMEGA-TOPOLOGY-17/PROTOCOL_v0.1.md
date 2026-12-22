# Ω-Topology-17 — Protocol v0.1

**Status:** exploratory computational test. The protocol and initial results were produced in the same research cycle; this is not an independently preregistered confirmatory study.

## Question
Can a dependency graph identify the exact downstream impact boundary of changed base facts and recompute only affected derived claims without leaving stale values?

## Model
- Directed acyclic graph (DAG).
- 40 base facts and 180 derived claims.
- Each derived claim has 1–3 alternative support rules; each rule depends on 1–2 earlier nodes.
- A derived claim is true when at least one support rule has all premises true.
- 100 seeds; 3 perturbation scenarios; 3 algorithms = 900 runs.

## Perturbations
1. Local: flip one base fact.
2. Clustered: flip three base facts selected for overlapping downstream influence.
3. Broad: flip 10 of 40 base facts.

## Algorithms
- FULL: recompute all 180 derived claims.
- LOCAL: identify the union of all descendants of changed base facts and recompute those nodes in topological order.
- RADIUS2: negative control that recomputes only descendants within two dependency edges.

## Metrics
- Number of derived nodes actually affected.
- Number of nodes recomputed.
- Mismatches against full recomputation.
- Stale affected nodes.
- Unintended changes to unaffected derived nodes.

## Null / expected outcomes
- H0a: LOCAL does not reduce recomputation relative to FULL.
- H0b: LOCAL produces at least one mismatch relative to FULL.
- Negative-control expectation: RADIUS2 may leave stale descendants beyond its fixed depth.

## Limitations
- The graph is acyclic; cyclic dependency handling is not tested.
- Base facts are Boolean and changes are explicit flips, not noisy evidence updates.
- The model assumes dependency edges and support rules are known and correct.
- Computational work is approximated by count of recomputed nodes, not wall-clock runtime or memory.
- This tests propagation and boundary detection, not semantic understanding or autonomous detection of changes.
