# Ω-Topology 03 — Results

**Date:** 2026-12-23  
**Status:** SUPPORTED (narrow model comparison); Ω derivation NOT ESTABLISHED; physical interpretation UNRESOLVED.

## Execution
The Python model was executed in the analysis environment using Python 3 and NumPy. The saved repository script contains the executed algorithm. Seeds: 4000–4019. All 40 graph runs remained connected.

## Mean results across 20 paired seeds

| Metric | Local co-activation | Matched random |
|---|---:|---:|
| Created dynamic edges | 194.05 | 194.05 |
| Deleted dynamic edges | 138.70 | 146.30 |
| Surviving dynamic edges | 55.35 | 47.75 |
| Final cycle rank | 55.35 | 47.75 |
| Triangles | 139.15 | 12.00 |
| Mean lifetime (steps) | 282.15 | 236.41 |
| Median lifetime (steps) | 181.45 | 142.93 |
| Mean cycle length at edge birth | 3.007 | 4.370 |

The number of edge-creation events was matched exactly within every seed pair. Local minus random paired mean differences:
- Triangles: +127.15
- Mean edge lifetime: +45.74 steps
- Median edge lifetime: +38.53 steps
- Mean cycle length at birth: −1.362
- Final cycle rank: +7.60

The local condition had more triangles and longer-lived dynamic edges in all 20 paired seeds. Final cycle rank was higher in 16/20 local runs and lower in 4/20.

## Interpretation
A local temporal co-activation rule, without a prescribed cycle length or graph-distance target, produced a markedly different topology from matched random edge addition. It generated shorter fundamental cycles and more triangles, and its dynamic edges persisted longer on average under this parameterization.

This is evidence that local interaction history can bias graph organization away from a random null. It is not evidence that cycles or higher-order topology emerge without any organizing rule: temporal co-activation is itself an organizing rule. Nor does this test show that the system generates compatible 2-cells or the chain identity d₁d₀=0.

## Important limitations
1. The initial path is a permanent connectivity scaffold.
2. The local rule explicitly uses temporal co-activation over a five-state history window.
3. The local and random processes are matched for the number of edge-creation events, but the edge-addition schedules differ: local attempts occur every five steps; random additions are spread to match the event count.
4. The parameter set is a single preregistered point, not a robustness map.
5. Lifetime is measured for dynamic edges, not for independently defined higher-order faces.

## Next experiment
Run a preregistered parameter sweep over reinforcement, decay, history window, and walker count; include a time-shuffled co-activation control that preserves marginal node visitation but destroys temporal order. Then test whether any higher-order incidence structure can be inferred from persistent cycles without inserting it by hand.
