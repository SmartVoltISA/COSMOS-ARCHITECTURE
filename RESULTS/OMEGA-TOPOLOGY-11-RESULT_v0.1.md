# Ω-Topology-11 — Exploratory result v0.1

## Execution
The saved model was run for 30 paired seeds × 5 conditions × 160 ticks = 150 runs. The main gossip setting was delay 1–3 ticks and per-message delivery probability 0.75.

## Main results
| Condition | Train success | Held-out success | Connected ticks | Final components | Mean edges | Repairs |
|---|---:|---:|---:|---:|---:|---:|
| none | 10.77% | 10.57% | 5.10% | 28.00 | 5.38 | 0.0 |
| random | 92.15% | 93.31% | 38.44% | 2.10 | 42.00 | 160.0 |
| central | 99.44% | 63.65% | 10.31% | 8.23 | 28.14 | 143.6 |
| local | 99.44% | 63.65% | 10.31% | 8.23 | 28.14 | 143.6 |
| gossip | 99.44% | 59.07% | 9.23% | 8.33 | 28.24 | 143.7 |

## Paired comparisons (30 seeds; bootstrap 95% intervals)
- Gossip − local, training: 0.00 percentage points; identical in all 30 paired seeds.
- Gossip − local, held-out: −4.57 pp; 95% interval −17.21 to +7.76 pp. No clear improvement.
- Gossip − local, connectivity: −1.08 pp; 95% interval −6.46 to +3.33 pp. No clear improvement.
- Gossip − random, held-out: −34.24 pp; 95% interval −47.79 to −20.56 pp.
- Gossip − random, connectivity: −29.21 pp; 95% interval −35.33 to −23.13 pp.
- Local − random, held-out: −29.67 pp; 95% interval −43.16 to −16.57 pp.
- Local − random, connectivity: −28.13 pp; 95% interval −34.10 to −21.83 pp.

## Communication
In the main gossip condition, mean messages sent per run: 25,896; delivered by the end of the run: 19,198; dropped: 6,472. Additional messages remained in flight at the end of the 160-tick window, so sent does not equal delivered plus dropped.

## Sensitivity
Across delay maxima {1, 3, 5} and delivery probabilities {0.50, 0.75, 0.95}, gossip training success stayed at 99.44% in all nine cells. Held-out success ranged from 55.12% to 63.45%; connected-tick fraction ranged from 7.92% to 10.00%. No monotonic improvement with higher delivery probability or shorter delay was observed. More successful delivery did not reliably improve generalization.

## Interpretation
1. Endpoint-local memory is sufficient to reproduce the central controller's outcomes in this particular model. The local and central modes were identical across all paired seeds because each observed edge updates both endpoints symmetrically and the repair rule selects the same strongest remembered edge.
2. Gossip did not improve training performance, held-out performance, or global connectivity over local memory. Its additional information can introduce competing evidence at nodes and alter mutual nominations; more communication is not automatically better.
3. Random rewiring retained substantially more global connectivity and held-out task performance, at the cost of ignoring task-specific evidence.
4. The strongest supported conclusion is a trade-off between task-conditioned memory repair and broad structural redundancy. Neither condition establishes autonomous self-maintenance or general intelligence.

## Status
**UNRESOLVED / exploratory.** The tested gossip protocol did not demonstrate a benefit. The result is specific to this topology, task distribution, forwarding rule, and parameter range. A follow-up should test whether selective, confidence-weighted, provenance-preserving messages outperform unfiltered top-three gossip, with a frozen protocol and independent replication.
