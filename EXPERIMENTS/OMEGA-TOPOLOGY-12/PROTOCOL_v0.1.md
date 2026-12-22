# Ω-Topology-12 — Protocol v0.1

**Status:** exploratory. Protocol and result were developed in the same research cycle; this is not an independently preregistered confirmatory experiment.

## Question
Can provenance-aware local memory reduce false structural repairs compared with raw evidence counting, and what is the cost of requiring independent-source quorum?

## Environment
- 28 nodes; initial cycle plus 14 random chords (42 edges).
- Six training source-target pairs and two held-out pairs, generated per seed.
- 160 ticks per run; one existing edge is randomly removed per tick.
- A successful training path creates evidence reports attributed to its edge endpoints.
- At each tick, each of 28 sources has a 30% chance to inject one noisy claim about a randomly selected currently missing edge to one randomly selected receiver.
- Each node stores evidence by candidate edge and source identity.
- Each node's trust for a source starts at 0.5. Trust increases by 0.08, capped at 1.0, only when that receiver independently observes the same edge in a successful training path. Unsupported claims remain uncertain; no negative update or trust decay is implemented.
- A repair requires both endpoints to nominate one another.

## Conditions
1. **raw:** candidate score is the total number of reports.
2. **trust:** candidate score is the sum of report counts weighted by the receiver's current trust in each source.
3. **quorum:** candidate score is the number of distinct sources; repair is additionally allowed only if each endpoint has at least two distinct source IDs for that edge.

## Replication and metrics
- 40 paired seeds (121000–121039), three conditions, 160 ticks each: 120 runs.
- Mean training-task success and held-out-task success (path length ≤7), fraction of ticks globally connected, final component count, repair count, and false-repair rate.
- A false repair is an added edge that was not present in the initial graph. This is an evaluation-only label; controllers do not access the initial-edge oracle.
- Paired bootstrap confidence intervals use 20,000 resamples of the 40 paired seeds.

## Null hypotheses
- H0a: trust weighting does not reduce false-repair rate relative to raw counting.
- H0b: quorum does not reduce false-repair rate relative to raw counting.
- H0c: trust or quorum does not improve held-out task success relative to raw counting.

## Limitations
- Noise is injected as one receiver's report per false claim; the quorum rule requires two distinct sources at both endpoints. This asymmetry strongly favors rejection of isolated false reports and may overstate quorum's robustness.
- Trust receives positive corroboration but no negative evidence, decay, calibration test, or adversarial source model.
- The model does not test semantic novelty, strategic deception, authenticated identities, or realistic bandwidth constraints.
- One topology size, task distribution, damage rate, and noise rate are used. Results are exploratory and require preregistered replication and sensitivity analysis.
