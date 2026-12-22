# Ω-Topology-20 — Protocol v0.1

**Status:** exploratory synthetic computational test; not independently preregistered.

## Question
How do cyclic dependencies, noisy audits, and delayed evidence affect impact-boundary detection and belief revision?

## Model
- 24 Boolean base facts and 80 derived claims.
- Derived claims use 1–2 alternative AND-support rules combined by OR.
- Eight bidirectional dependency injections create cyclic components.
- Cyclic Boolean equations are evaluated using the least fixed point, initialized with all derived claims false.
- Three base facts are flipped per run; full fixed-point recomputation is the oracle.
- 40 seeds × 3 noise/delay conditions × 3 methods = 360 runs.

## Conditions
| Condition | Hidden true edges | False edges added | Audit delay parameter |
|---|---:|---:|---:|
| Low noise | 10% | 5% | 1 |
| Medium noise | 25% | 15% | 3 |
| High noise | 40% | 30% | 6 |

Each observed edge receives an audit label with an 8% label-error probability. A delay-dependent random subset of audit results is unavailable at decision time.

## Methods
- FIXED: use the initially observed dependency map.
- TRUST: retain only edges with available positive audit evidence.
- SCC: retain positive audited edges and provisionally retain unaudited edges inside observed strongly connected components.

## Metrics
Impact-boundary precision and recall; false-positive and false-negative affected nodes; state mismatches against full recomputation; inferred edge count; number of inferred nontrivial strongly connected components.

## Limitations
This is a synthetic mechanism test, not a model of real-world truth discovery. The simulator knows the complete graph; the tested methods do not. Audit labels are generated from graph truth with a fixed error rate. The SCC method's provisional rule is heuristic. The implementation's local recomputation uses the true support-rule structure but treats unavailable/missing premises as absent when evaluating a candidate rule; this creates a deliberately imperfect operational approximation. Therefore state mismatch results combine boundary-detection and incomplete-rule evaluation effects. The experiment does not establish autonomous discovery of hidden dependencies, nor does it prove a universal SCC policy.
