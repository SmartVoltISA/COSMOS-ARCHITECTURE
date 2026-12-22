# Ω-Topology-08 — Exploratory result v0.1

## Executive result
The system exploited stable opaque endpoint signatures to reconstruct useful edges for the six training tasks, but it did not generalize to the two held-out tasks. Random rewiring achieved the strongest overall and held-out performance in this setup.

This is a negative result for the stronger claim that recovering observed relations is sufficient to infer a transferable functional organization.

## Run accounting
- 150 runs: 30 paired seeds × 5 arms.
- 30 vertices; initial cycle plus 15 random chords (45 edges).
- 6 training tasks and 2 held-out tasks per seed.
- 220 ticks; one random edge removed per tick.
- Inference arms observe local endpoint beacons carrying a stable opaque signature for each training pair. The shuffled control permutes destination signatures every tick.
- The saved Python model was executed locally with 30 replicates and 220 ticks; output CSV was generated.

## Aggregate results

| Arm | Mean success, all 8 | Final success, all 8 | Mean held-out success | Final held-out success | Global connected time |
|---|---:|---:|---:|---:|---:|
| No repair | 8.07% | 0.00% | 8.17% | 0.00% | 3.30% |
| Local walk co-activation | 46.64% | 28.33% | 42.27% | 20.00% | 5.61% |
| Random rewiring | 92.58% | 91.25% | 93.37% | 93.33% | 33.53% |
| Stable-signature inference | 77.87% | 75.00% | 11.48% | 0.00% | 4.32% |
| Shuffled-signature control | 82.46% | 77.92% | 29.90% | 11.67% | 5.65% |

## Paired seed comparisons
Bootstrap intervals use 20,000 resamples of the 30 paired seed-level means.

Mean all-task success:
- Inferred minus shuffled: −4.59 percentage points; 95% bootstrap interval [−6.58, −2.80].
- Inferred minus random: −14.72 points; interval [−15.98, −13.39].
- Inferred minus local: +31.22 points; interval [+25.06, +37.56].
- Random minus local: +45.94 points; interval [+39.61, +52.41].

Mean held-out task success:
- Inferred minus shuffled: −18.42 points; interval [−26.35, −11.24].
- Inferred minus random: −81.89 points; interval [−84.70, −78.94].
- Inferred minus local: −30.78 points; interval [−38.89, −22.58].

These intervals quantify variation across the selected seeds under this model; they do not correct for model-selection bias or lack of preregistration.

## Interpretation
1. **Association learning worked narrowly.** The stable-signature mechanism achieved 77.87% mean success over all eight tasks, consistent with preserving much of the six observed training relations.
2. **Transfer failed.** Mean held-out success was only 11.48%, and final held-out success was zero. The system learned relations indicated by its signal channel; it did not infer a general principle that transferred to unseen pairs.
3. **Random rewiring was strongest.** It maintained approximately 45 edges and achieved 92.58% mean total success and 93.37% held-out success. In this graph size and failure regime, broad redundancy beat sparse task-specific reconstruction.
4. **Shuffling was not a clean zero-information baseline.** Randomly reassigned signatures still create accidental repeated associations over time. Its nonzero performance is therefore expected; it should be interpreted as a corrupted-signal control, not no-signal control.
5. **Global connectivity is not the same as task success.** Random rewiring achieved much higher connected time than inference, but task performance was measured separately. The sparse inferred graph could preserve some training pairs while fragmenting globally.

## Important limitations
- The stable shared signature is an explicit information channel that links task endpoints. This is not inference from completely unstructured observations.
- The inference controller has access to all local beacon events and aggregates them centrally; distributed implementation was not tested.
- Only one parameter setting and 30 seeds.
- The protocol was not independently preregistered.
- The shuffled control retains accidental correlations.
- No claim about general intelligence, consciousness, physical spacetime, or a fundamental Ω law follows.

## Next experiment: Ω-Topology-09
Remove the shared stable signature. Give each endpoint only local, noisy observations and test whether repeated interaction, prediction error, and feedback can establish useful relations. Include a strict no-information control, a shuffled-observation control, and held-out task generalization. Pre-register the inference rule and thresholds before running.
