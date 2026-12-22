# Ω-Topology-10 — Protocol v0.1

**Status:** exploratory; protocol recorded with results rather than independently preregistered. Replication must freeze the protocol before execution.

## Question
Can locally stored transition experience support decentralized repair, without any node holding a complete graph or global task table? How does this compare with centralized memory and random rewiring?

## Environment
- 28 vertices; initial cycle plus 14 random chords (42 edges).
- Eight source-target tasks per seed: six training and two held-out.
- 160 structural ticks.
- One extant edge is removed uniformly at random each tick.
- At each tick, the six training tasks are probed. If a path exists, the path is traversed and each endpoint locally records the traversed transition.
- Task success is an available path of at most seven edges.
- The two held-out pairs are used only for evaluation; they do not contribute to memory.

## Modes
1. **None:** no memory and no repair.
2. **Random:** add one uniformly selected missing edge per tick.
3. **Central:** a global memory counter aggregates successful traversals; restore the missing remembered edge with the highest count.
4. **Distributed:** each node stores only its own incident successful transitions. Each node nominates its highest-count missing remembered neighbor; a repair is permitted only when both endpoints nominate one another. At most one mutually nominated edge is restored per tick.

The central and distributed modes receive the same local traversal evidence. The central mode aggregates it globally; the distributed mode retains endpoint-local counters and uses mutual local nomination. Neither mode receives a hidden-task label or uses held-out task pairs for repair.

## Replication
- 30 paired seeds: 101000–101029.
- Four modes per seed; 120 runs total.
- 160 ticks per run.
- Same initial graph and task pairs within each seed.

## Metrics
Mean training-task success, mean held-out-task success, fraction of ticks with global connectivity, final component count, mean edge count, and number of repairs.

## Null hypotheses
- H0a: distributed local memory does not differ from centralized memory in training-task preservation.
- H0b: distributed local memory does not improve held-out task performance over no-memory or random controls.
- H0c: local memory-based repair preserves global connectivity as effectively as random rewiring.

## Limits
The environment centrally schedules training probes and computes shortest paths to provide episodes. Nodes do not receive the whole graph or held-out task labels, but the simulation is not a fully decentralized agent environment. Training path traversal itself provides a local observation of successful transitions. Only one parameter point and 30 seeds; no independent preregistration. No physical-law or consciousness claim follows.
