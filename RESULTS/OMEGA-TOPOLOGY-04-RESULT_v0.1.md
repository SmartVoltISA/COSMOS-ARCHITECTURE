# Ω-Topology 04 — Results

**Date:** 2026-12-23  
**Status:** SUPPORTED for a temporal-order effect on local edge selection in this controlled replay.  
**Ω derivation:** NOT ESTABLISHED.

## Main results

Twenty paired seeds (5000–5019) were run in three arms. Each ordered run created 239 dynamic edges; paired shuffled and random arms were constrained to the same 239 successful additions.

| Metric | Ordered history | Time-shuffled | Random control |
|---|---:|---:|---:|
| Created edges | 239 | 239 | 239 |
| Deleted edges | 220 | 220 | 220 |
| Surviving dynamic edges | 19 | 19 | 19 |
| Final cycle rank | 19 | 19 | 19 |
| Mean triangles | 18.95 | 2.75 | 1.95 |
| Mean cycle length at birth | 3.027 | 4.803 | 5.091 |
| Mean dynamic-edge lifetime | 91.423 | 91.423 | 91.180 |
| Median dynamic-edge lifetime | 95 | 95 | 95 |

The ordered arm produced more triangles than the time-shuffled arm in all 20 paired seeds. Mean paired difference in triangle count: +16.20. Mean paired difference in cycle length at birth: −1.776.

Every shuffled agent's per-node visit histogram matched its original histogram exactly. All 20 paired runs matched edge-creation counts across the three arms. All graph runs remained connected.

## Interpretation

The result supports a narrow claim: **the order of recent node visits contains information that changes which edges a local co-activation rule selects, even when each agent's total visit count for every node is held fixed.**

This does not establish that time is an independent physical substance or that temporal order alone creates persistent structure. The tested edge-selection rule explicitly reads short temporal windows, so it is expected to respond to sequence order.

## Important null result

Dynamic-edge lifetimes were effectively identical between ordered and shuffled arms. This is not evidence that temporal order has no effect on persistence in general; in this design, movement and reinforcement were replayed identically on the fixed path, and newly created edges did not affect movement or receive traversal reinforcement. Therefore the lifetime metric was structurally unable to distinguish the two history conditions. This design limitation is recorded rather than omitted.

## Limitations
1. The permanent path is a fixed connectivity scaffold.
2. Time-shuffled traces are surrogate sequences, not valid physical walks.
3. New edges do not feed back into movement.
4. The history window and scoring rule are chosen by the experimenter.
5. This test does not generate 2-cells or test ∂₁∂₂ = 0.

## Next experiment
Introduce controlled movement feedback through newly formed edges, while preserving a paired surrogate that shuffles temporal order within each agent and matches marginal visit frequencies as closely as possible. Then sweep movement speed, reinforcement, and decay. Pre-register persistence and cycle-structure metrics before running.
