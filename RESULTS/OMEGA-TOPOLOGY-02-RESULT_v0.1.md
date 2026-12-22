# Ω-Topology 02 — Results

**Date:** 2026-12-23  
**Status:** SUPPORTED (narrow graph-level result); physical interpretation UNRESOLVED; Ω derivation NOT ESTABLISHED.

## Experimental output
Twenty deterministic seeds (1000–1019) were run in each arm. Each graph began with 48 vertices and a path, then received 70 added edges. Each run generated 70 path-closing cycles; total cycles per arm: 1,400.

| Metric | Local closure | Random edge addition |
|---|---:|---:|
| Mean cycle length | 4.000 | 5.344 |
| Median cycle length | 4 | 4 |
| Minimum / maximum length | 4 / 4 | 3 / 37 |
| Mean triangle count | 0 | 15.15 |
| Mean graph cycle rank | 70 | 70 |
| Mean rank(C) | 70 | 70 |
| Maximum |BC| entry | 0 | 0 |

The local rule produces only length-4 cycles in this parameterization because it repeatedly closes a shortest eligible path of length 3. Random edge addition produces a broader cycle-length distribution and more triangles. Both arms have the same graph cycle rank because they receive the same number of added edges while remaining connected.

## Negative control
Reversing one edge coefficient in one recorded local cycle changed the L1 norm of B C from 0 to 4. The incidence audit detects the broken cycle representation.

## Conclusion
A local distance-based edge-addition rule can generate a repeatable population of short cycles without predefined faces. Relative to random edge addition at matched graph size and edge count, this rule concentrates cycle length at four and suppresses triangles in this setup.

However, the construction explicitly chooses endpoints at distance three and records the path closed by the new edge. It demonstrates a designed local cycle-closure mechanism, not spontaneous emergence of topology. B C = 0 follows because each recorded object is a closed path-plus-edge chain.

## Next discriminating experiment
Remove the explicit target-distance rule. Let edge reinforcement, decay, and local competition operate using only local state. Then measure whether stable cycles and compatible higher-order incidence relations appear more often than under a matched random null model. Pre-register cycle persistence, cycle-rank growth, and boundary-consistency metrics before running.
