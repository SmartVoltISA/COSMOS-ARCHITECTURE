# Ω-Topology-06 — Exploratory result v0.1

## Executive result
The dynamic graph did **not** maintain connectivity on its own. In the no-damage/no-repair baseline, the mean final component count was 9.67 and the graph was connected for only 38.8% of ticks. Under deliberate damage and no repair, the mean final component count rose to 11.97 and connected time fell to 34.7%.

Both explicit repair controllers restored final connectivity in all 30 damage runs. This is evidence that the tested repair interventions work in this toy model; it is not evidence of spontaneous self-repair.

## Run accounting
- 120 runs total: 30 each for no-repair + damage, random-repair + damage, targeted-repair + damage, and no-damage/no-repair baseline.
- 32 vertices, 8 agents, 400 ticks, 2 movement rounds per tick.
- alpha 0.25; decay 0.015; edge prune threshold 0.18.
- Damage: random removal of 20% of extant edges at tick 200.

## Aggregate results

| Condition | Final components (mean) | Connected ticks | Final giant component | Recovery ticks* | Repair edges added |
|---|---:|---:|---:|---:|---:|
| No repair, no damage | 9.67 | 38.8% | 55.9% | n/a | 0 |
| No repair, damage | 11.97 | 34.7% | 44.6% | none observed | 0 |
| Random repair, damage | 1.00 | 98.9% | 100% | 1.77 | 25.73 |
| Targeted repair, damage | 1.00 | 99.0% | 100% | 1.35 | 21.93 |

*Recovery time is calculated only for the 26/30 runs in each repair arm that were disconnected immediately after damage. Four runs per arm remained connected immediately after the damage operation, so recovery time is not applicable to those runs.

Additional observations:
- Mean damage-time component count: 6.90 in no-repair runs, 3.17 in random-repair runs, 2.97 in targeted-repair runs. This metric is measured immediately after edge removal and before the repair controller acts.
- Mean normalized visitation entropy: 0.845–0.848 across damaged arms and 0.854 in the no-damage baseline. No major separation appeared.
- Mean final single-edge traffic share: 0.174–0.175 in damaged arms and 0.158 in the no-damage baseline. No evidence here that repair simply concentrated all traffic on one edge.
- Targeted repair used about 3.8 fewer repair edges per run than random repair and had a shorter mean recovery time (1.35 vs 1.77 ticks). This difference is modest and requires a paired statistical analysis and replication before claiming superiority.
- Triangle counts and cycle rank did not show a clear advantage for targeted repair; connectivity restoration is the robust result.

## Interpretation
1. **Self-preservation: not demonstrated.** Even without deliberate damage, the graph fragmented under the tested reinforcement/decay/pruning dynamics. Initial connectivity is not maintained.
2. **Self-repair: demonstrated only under explicit repair control.** Both controllers restored connectivity in all 30 runs by the end. The repair rule is an imposed mechanism, not a property that emerged unaided.
3. **Targeted vs random repair: unresolved.** Targeted repair appears somewhat more economical in this run, but the experiment was not designed or powered to establish a reliable difference.
4. **Self-restructuring: not yet tested as a functional-preservation question.** Triangle and cycle metrics were recorded, but no independent function was specified whose preservation could be assessed during rewiring.

## Limitations
- One fixed parameter point; no parameter sweep or sensitivity analysis.
- Initial cycle is a starting condition, not a permanent scaffold.
- One bridge per tick is a strong, explicit controller.
- Isolated-agent relocation is an explicit mobility fallback.
- Protocol was not independently preregistered before execution; results are exploratory.
- No claim about physical spacetime, Maxwell equations, photons, or a derivation of Ω follows from this experiment.

## Next experiment: Ω-Topology-07
Pre-register a paired parameter sweep. Compare no-repair, random repair, and targeted repair over multiple decay/reinforcement regimes; include attack severity levels; quantify time-to-fragmentation before damage; use paired bootstrap confidence intervals for recovery time and repair effort; define a functional invariant before testing self-restructuring.
