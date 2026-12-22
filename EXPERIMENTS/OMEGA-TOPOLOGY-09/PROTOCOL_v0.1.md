# Ω-Topology-09 — Protocol v0.1

**Status:** exploratory protocol recorded with results, not independently preregistered. A confirmatory run must freeze this protocol before execution.

## Question
Can a system use local interaction outcomes and prediction errors to maintain useful relations without receiving a shared endpoint identifier? Does the learned organization transfer to held-out tasks?

## Environment and task
- 24-node undirected graph, initialized as a cycle plus 12 random chords (36 edges).
- Six training source-target tasks and two held-out tasks, sampled once per seed.
- A task episode begins at its source. The target is not supplied to the policy; the environment emits a terminal reward only when the walker reaches it.
- The policy has no target-conditioned state and shares one transition-value table across all tasks.
- Episode horizon: 24 steps.
- Each structural tick removes one uniformly random extant edge.
- 100 structural ticks per run.

## Mechanisms
1. **None:** edge failures only.
2. **Random:** one uniformly selected missing edge is added per tick.
3. **Local:** four short random walks produce local co-visitation counts; the most repeated eligible missing pair is added.
4. **Feedback:** six training episodes per tick. On reaching the terminal reward, the agent reinforces transitions along the successful path with discounted local credit (0.92 per backward step). The policy uses its learned transition values with epsilon exploration. If it attempts a remembered transition whose edge has disappeared, the local prediction error is counted; after two failures, that edge is restored.
5. **Shuffled feedback:** same learner and repair rule, but each training source is paired with a randomly selected training target on each episode. This corrupts stable source-target feedback.

The feedback controller sees the current node, available neighbors, its own learned transition values, and a scalar terminal reward on reaching the target. It does not receive a shared event identifier, a target label, or a target-conditioned Q table. The environment still schedules training episodes and knows which node emits terminal reward.

## Evaluation
After each structural tick, evaluate all six training tasks and both held-out tasks without updating learned values. Success means reaching the target within 24 steps. Report average episode success over ticks, global connected-time fraction, final component count, edge counts, and number of prediction-error repairs.

## Replication
- 30 paired seeds: 99000–99029.
- Five arms per seed; 150 runs total.
- 100 ticks per run.
- Identical initial graph and task pairs within each seed.

## Null hypotheses
- H0a: reward-guided local learning does not improve training-task success over shuffled feedback.
- H0b: reward-guided learning transfers to held-out tasks.
- H0c: reward-guided repair preserves global connectivity as effectively as random rewiring.

## Limits
The environment supplies a terminal reward at the task target, so the agent receives outcome information even though no endpoint identifier is shared. The task schedule is external. This tests local reward-driven route learning and repair, not discovery of arbitrary goals or fully autonomous task formation. Fixed parameters and 30 seeds; no physical-law or consciousness claim is implied.
