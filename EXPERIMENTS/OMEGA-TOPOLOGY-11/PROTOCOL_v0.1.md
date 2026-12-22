# Ω-Topology-11 — Protocol v0.1

**Status:** exploratory. Protocol and first result were created in the same research cycle; this is not an independently preregistered confirmatory test.

## Question
Can delayed, lossy, graph-routed exchange of local evidence improve decentralized structural repair over endpoint-local memory alone?

## Model
- 28 nodes; initial cycle plus 14 random chords (42 edges).
- 6 training source-target pairs and 2 held-out pairs, generated per seed.
- 160 ticks per run; one uniformly selected existing edge is removed per tick.
- Training episodes traverse currently available shortest paths; nodes on each traversed edge record endpoint-pair evidence.
- Task success means a path of at most 7 hops exists.
- 30 paired seeds (111000–111029), five conditions, 150 runs total.

## Conditions
1. none: no repair.
2. random: add one uniformly random missing edge per tick.
3. central: global evidence counter chooses a missing edge with maximal evidence.
4. local: each node nominates its strongest remembered missing neighbor; repair requires mutual nomination.
5. gossip: same mutual-nomination rule, but evidence records can propagate only over currently active edges. Each directed active edge sends up to three strongest records per tick; each message is delivered with probability 0.75 and delayed 1–3 ticks. Lost messages are discarded.

## Metrics
Mean training task success, held-out task success, fraction of ticks globally connected, final component count, mean edge count, repair count, and message traffic.

## Null hypotheses
- H0a: gossip does not improve held-out task success over local memory.
- H0b: gossip does not improve global connectivity over local memory.
- H0c: gossip does not improve held-out success over random repair.

## Fixed parameters and limitations
- Single network size, task count, damage rate, and parameter point for the main comparison.
- The central condition has global evidence access; it is an upper-information reference, not a physically distributed implementation.
- Gossip uses bounded top-three forwarding, max-value merge, and no explicit message authentication or bandwidth cost beyond message count.
- Held-out pairs are not used to generate evidence, but graph changes can affect their path availability.
- This model does not test autonomous discovery of arbitrary new semantics; it tests propagation of evidence about endpoint pairs already encountered during training.
- Sensitivity analysis was run for delay maxima 1, 3, 5 and delivery probabilities 0.50, 0.75, 0.95 (30 seeds each). These are exploratory robustness checks, not independent confirmatory replications.
