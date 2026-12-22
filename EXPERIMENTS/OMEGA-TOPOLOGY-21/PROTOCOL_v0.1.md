# Ω-Topology-21 — Protocol v0.1

**Status:** exploratory computational test; reproducibility checked by two independent process executions. Not an independently preregistered confirmatory study.

## Question
Can a system preserve uncertainty and contradiction while evaluating cyclic dependencies, and how does that compare with forcing all evidence into Boolean truth values?

## Model
- 30 Boolean base facts and 100 derived claims.
- Each derived claim has 1–2 alternative support rules; each rule contains 1–3 premises.
- Ten bidirectional dependency injections create cyclic dependencies among derived claims.
- Ground-truth derived values are computed by Boolean least-fixed-point semantics, initialized with all derived claims false.
- Each base fact receives 2–4 noisy reports; reports can be missing, flipped, or contradictory.
- 100 seeds × 3 evidence conditions × 4 methods = 1,200 runs.

## Evidence conditions
| Condition | Missing report probability | Flip probability | Conflict injection probability |
|---|---:|---:|---:|
| Low | 5% | 5% | 5% |
| Medium | 20% | 15% | 20% |
| High | 40% | 25% | 40% |

## Methods
- BOOLEAN: lossy baseline. Any positive report makes a base fact true; no positive report makes it false. Conflict and missing evidence are not representable.
- KLEENE3: strong Kleene three-valued logic (TRUE / FALSE / UNKNOWN). Contradictory positive and negative reports are mapped to UNKNOWN.
- BELNAP4: four-valued Belnap evidence pairs (TRUE, FALSE, UNKNOWN, CONFLICT), evaluated by monotone least-fixed-point iteration.
- BELNAP4_SCC: same four-valued operators, solved component-by-component over the graph's strongly connected component condensation DAG.

## Metrics
- Accuracy among resolved derived claims only.
- Coverage: fraction of derived claims resolved as TRUE or FALSE.
- Conflict rate and unknown rate.
- Number of resolved claims that disagree with the Boolean ground truth.
- Fixed-point iteration count (global rounds for global methods; sum of per-component rounds for SCC method).

## Limitations
- Synthetic monotone Boolean support rules; no non-monotone negation or temporal rule semantics.
- Ground truth is known to the simulator; this tests inference under noisy reports, not autonomous truth discovery.
- The Boolean baseline uses a deliberately simple positive-wins collapse.
- Accuracy is conditional on resolved claims; it must always be read together with coverage.
- The SCC method changes scheduling, not the underlying four-valued semantics.
