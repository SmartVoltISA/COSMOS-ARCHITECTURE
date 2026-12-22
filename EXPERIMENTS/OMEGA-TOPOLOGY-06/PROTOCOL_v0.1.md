# Ω-Topology-06 — Experimental protocol v0.1

**Status:** exploratory protocol documented alongside the first run; it was not independently preregistered before execution. Treat findings as exploratory until a preregistered replication.

## Question
Can a dynamic graph preserve global connectivity without a permanent scaffold, and can an explicit repair rule restore connectivity after edge loss?

## Model
- 32 vertices; initial cycle graph (initial condition only, not a permanent scaffold).
- 8 agents; 2 movement rounds per structural tick; 400 structural ticks.
- Weighted random walk: transition probability proportional to current edge weight.
- Traversed edge reinforcement: alpha = 0.25.
- Multiplicative edge decay: delta = 0.015 per structural tick.
- Prune an edge when weight < 0.18.
- Every 5 ticks, add at most one edge selected by local co-activation in the agents' recent histories (lags 2–5; score 1/(lag−1)).
- If an agent is isolated, it is relocated uniformly to a vertex. This is an explicit mobility fallback, not spontaneous movement through a disconnected component.

## Experimental arms
1. **No repair:** no component-bridging controller.
2. **Random repair:** when disconnected, add one edge per tick between uniformly sampled vertices in the two largest components.
3. **Targeted repair:** when disconnected, add one edge per tick between the highest-visit vertices in the two largest components.
4. **No-damage baseline:** same dynamics, no deliberate damage and no repair controller.

All arms share the same underlying movement, reinforcement, decay, pruning, and co-activation rules. Repair is a separate intervention and must not be described as emergent self-preservation.

## Damage
At tick 200, remove a random 20% of extant edges in the three damage arms. Record component count immediately after removal. Recovery time is measured only for runs that are disconnected immediately after damage; it is the number of ticks until the graph first becomes connected again.

## Replication
- 30 seeds per arm.
- Seeds 86000–86029 for the three damage arms; paired seed per arm.
- No-damage baseline uses seeds 96000–96029.
- Total: 120 runs.

## Metrics
- Final number of connected components and giant-component fraction.
- Fraction of all ticks for which the graph is connected.
- Recovery time after damage, conditional on damage producing disconnection.
- Number of repair edges added.
- Edge count, triangle count, cycle rank (E − V + C).
- Normalized node-visitation entropy.
- Maximum single-edge share of cumulative traffic (route concentration).

## Null hypotheses
- H0a: without a repair controller, endogenous movement and co-activation are sufficient to maintain connectivity.
- H0b: targeted repair does not improve recovery or reduce repair effort relative to random repair.
- H0c: deliberate damage does not materially change connectivity relative to the no-damage baseline.

## Interpretation limits
This is one fixed parameter configuration, not a parameter sweep. The graph starts as a cycle, but those edges are subject to decay and pruning. The repair controller explicitly imposes bridges; its success demonstrates the controller's effect, not autonomous emergence. The experiment does not establish a physical-space, spacetime, or fundamental-physics result.
