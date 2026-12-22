# Ω-Topology-09 — Exploratory result v0.1

## Executive result
Local terminal reward and prediction-error repair improved performance on familiar training tasks, but transfer to held-out tasks remained weak. Random rewiring maintained global connectivity much better and achieved stronger held-out performance than the reward learner.

This rejects the strong claim that local reward-driven route learning alone is sufficient to infer a transferable organization in this setup.

## Run accounting
- 150 runs: 30 paired seeds × 5 arms.
- 24 vertices; initial cycle plus 12 random chords (36 edges).
- Six training tasks and two held-out tasks per seed.
- 100 structural ticks per run; one random edge removed per tick.
- 24-step task episodes.
- Feedback arm uses shared, non-goal-conditioned transition values; reward is emitted only on reaching the environmental target.
- Prediction-error repair restores a remembered missing transition after two failed attempts.

## Aggregate results

| Arm | Training success | Held-out success | Connected time | Final components | Mean edges |
|---|---:|---:|---:|---:|---:|
| No repair | 8.32% | 6.93% | 7.30% | 24.00 | 6.30 |
| Random rewiring | 45.00% | 42.08% | 44.97% | 2.03 | 36.00 |
| Local co-visitation | 34.59% | 32.17% | 11.20% | 8.20 | 35.56 |
| Reward feedback | 64.85% | 17.73% | 12.97% | 10.57 | 20.08 |
| Shuffled feedback | 49.12% | 12.40% | 12.60% | 12.47 | 18.50 |

## Paired seed comparisons
Bootstrap intervals use 20,000 resamples of the 30 paired seed-level means.

Training-task success:
- Feedback minus shuffled: +15.73 percentage points; 95% bootstrap interval [+7.82, +23.88]; feedback higher in 23/30 seeds.
- Feedback minus random: +19.85 points; interval [+13.16, +26.34]; feedback higher in 24/30 seeds.
- Random minus local: +10.41 points; interval [+6.92, +13.94].

Held-out success:
- Feedback minus shuffled: +5.33 points; interval [−1.27, +11.70]. The interval includes zero.
- Feedback minus random: −24.35 points; interval [−31.52, −16.95].
- Random minus local: +9.92 points; interval [+3.23, +16.65].

Global connected-time fraction:
- Feedback minus random: −32.00 points; interval [−39.03, −25.07].
- Random minus local: +33.77 points; interval [+26.53, +41.00].

These intervals describe seed variation in this exact model; they do not remove model-selection bias or the lack of independent preregistration.

## Interpretation
1. **Local feedback improves familiar-task learning.** Feedback reached 64.85% mean training success, versus 49.12% under shuffled feedback. The paired interval is above zero in this exploratory run.
2. **Transfer is not established.** Held-out success under feedback was 17.73%, far below random rewiring's 42.08%. Feedback's advantage over shuffled feedback on held-out tasks is uncertain because the paired interval includes zero.
3. **Prediction-error repair is selective and sparse.** The feedback arm added about 77.97 repair edges per run, but its mean graph size fell to about 20 edges. It did not preserve whole-graph connectivity.
4. **Random redundancy wins at global robustness.** Random rewiring maintained about 36 edges and kept the graph connected for 44.97% of ticks, versus 12.97% for feedback.
5. **The mechanism learns routes, not a general law.** It receives terminal reward from the environment and reinforces successful trajectories. The result does not show autonomous discovery of goals or a universal organizational principle.

## Limitations
- One fixed parameter point, 30 seeds, 100 ticks.
- Protocol was not independently preregistered.
- Training task schedule is externally supplied; target reward is local but not absent.
- Shared transition values are not goal-conditioned, which may limit multi-task learning.
- Held-out tasks are fixed per seed and not a broad distribution-shift test.
- No physical-space, spacetime, consciousness, or fundamental Ω derivation follows.

## Next experiment: Ω-Topology-10
Separate route learning from structural repair. Test whether local agents can coordinate repairs without a central shared Q table. Give each node only its own transition history and local prediction errors; allow messages only across active edges. Compare distributed memory, centralized memory, and no memory. Test whether the learned repair rule survives new task pairs and new graph topologies. Pre-register the protocol before execution.
