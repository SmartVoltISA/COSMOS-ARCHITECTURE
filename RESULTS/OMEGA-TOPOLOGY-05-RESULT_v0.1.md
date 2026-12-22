# Ω-Topology 05 — Full parameter sweep results

**Date:** 2026-12-23  
**Status:** SUPPORTED for the narrow graph-dynamics comparison; Ω derivation NOT ESTABLISHED; physical interpretation UNRESOLVED.

## Execution and matching
- 27 parameter combinations.
- 6 seeds per combination (7300–7305).
- 162 paired parameter/seed cells.
- 3 arms per cell; 486 final model runs.
- All three arms have exactly the same number of created edges within every paired cell.
- 32 nodes, 8 walkers, 500 structural ticks.
- The permanent path scaffold kept all graphs connected.

## Overall means

| Metric | Local history | Time-shuffled history | Random null |
|---|---:|---:|---:|
| Created dynamic edges | 73.09 | 73.09 | 73.09 |
| Deleted dynamic edges | 28.90 | 30.77 | 28.94 |
| Surviving dynamic edges | 44.19 | 42.32 | 44.14 |
| Final triangles | 88.62 | 81.42 | 20.35 |
| Mean observed edge lifetime (ticks) | 208.15 | 210.84 | 175.35 |
| Median observed edge lifetime (ticks) | 181.77 | 184.71 | 152.30 |
| Mean fundamental cycle length at birth | 3.02 | 3.10 | 4.69 |
| Dynamic-edge persistence Jaccard | 0.818 | 0.815 | 0.765 |

The local arm produced more triangles than the random null in all 27 parameter cells. Its mean triangle count exceeded random by 68.27. Mean observed lifetime exceeded random in all 27 parameter cells. Dynamic-edge persistence exceeded random in 25 of 27 cells.

## Time-order test

The local-history arm exceeded the time-shuffled arm in triangle count in 19 of 27 parameter cells, but the overall difference was modest (+7.20 triangles on average). The local arm did **not** have longer mean edge lifetime: its average was 2.69 ticks shorter. Dynamic-edge persistence was nearly identical (0.818 vs 0.815).

Therefore, this sweep does **not** establish a robust independent contribution from temporal ordering. The result is more consistent with the broader local co-activation content of history being important, while the specific ordering effect remains unresolved and parameter-dependent.

## Process-rate and parameter effects

### Decay
For the local arm, increasing decay strongly reduced organization and persistence:

| Decay δ | Triangles | Mean observed lifetime | Surviving dynamic edges | Dynamic persistence |
|---:|---:|---:|---:|---:|
| 0.005 | 146.81 | 283.05 | 68.24 | 0.87 |
| 0.015 | 83.00 | 201.16 | 42.63 | 0.82 |
| 0.030 | 36.04 | 140.23 | 21.70 | 0.76 |

Decay was the strongest tested control on persistence and retained structure.

### Reinforcement
For the local arm, increasing reinforcement from 0.10 to 0.50 reduced mean triangle count (135.81 → 48.28) and surviving dynamic edges (61.52 → 29.39). In this model, stronger reinforcement can concentrate movement on already-weighted routes, reducing exploration of alternative pairs. This interpretation is plausible but not separately measured as a visitation-entropy result.

### Movement rounds per structural tick
For the local arm:
- 1 round: mean observed lifetime 200.53 ticks; 97.72 triangles.
- 2 rounds: 213.75 ticks; 84.65 triangles.
- 4 rounds: 210.17 ticks; 83.48 triangles.

More movement per decay update modestly increased edge lifetime, while triangle counts declined. This is a rate-ratio effect: each additional movement round also adds more reinforcement opportunities before the next decay update. It is not an isolated physical-time result.

## Negative and structural controls
- Random edge addition had the same edge-creation count in every paired cell but produced far fewer triangles and longer fundamental cycles.
- The time-shuffled control preserved the multiset of visited nodes within each history window while removing the ordering used by the local candidate scorer.
- Dynamic-edge persistence was computed only over dynamic edges; the permanent scaffold was excluded.
- All graphs remained connected due to the fixed initial path.

## Conclusion
The strongest supported result is that a feedback-coupled local co-activation mechanism produces substantially more short-cycle structure than a matched random edge-addition null, across all 27 tested parameter combinations.

The strongest parameter effect is decay: faster decay reduces retained dynamic edges, cycle structure, and persistence. Reinforcement and movement-to-decay ratio also matter, but their effects are not simply monotonic across every metric.

The time-shuffled comparison does not support a strong, general claim that temporal order itself is the decisive factor. It remains an open question.

**Not established:** emergence of compatible 2-cells, the identity d₁d₀=0 from local dynamics, gauge symmetry, Maxwell theory, or any physical interpretation of Ω.

## Next experiment
Measure visitation entropy and route concentration directly. Then remove the permanent path scaffold only after introducing a separate connectivity-preservation mechanism, to test whether the graph can maintain connectivity through its own dynamics rather than through a fixed support.
