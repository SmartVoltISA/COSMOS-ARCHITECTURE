# Ω-Topology-19 — Exploratory result v0.1

## Execution
The saved model was executed directly with Python 3 for 40 graph seeds, 9 combinations of detection and false-edge rate, and 4 methods (FULL, RAW, TRUST, REVISED): 1,440 method rows. Each graph had 32 base and 120 derived nodes. A random 25% of candidate edges received exact synthetic audit labels.

## Overall means across all 9 parameter combinations

| Method | Impact recall | Impact precision | False-positive nodes | False-negative nodes |
|---|---:|---:|---:|---:|
| FULL oracle | 1.0000 | 1.0000 | 0.00 | 0.00 |
| RAW candidates | 0.6086 | 0.7925 | 6.66 | 16.16 |
| TRUST threshold | 0.4052 | 0.9117 | 1.43 | 24.67 |
| REVISED after audit | 0.5959 | 0.8304 | 4.94 | 16.69 |

## Effect of false-edge injection

| False-edge rate | RAW precision | REVISED precision | RAW false positives | REVISED false positives |
|---|---:|---:|---:|---:|
| 5% | 0.9222 | 0.9386 | 1.62 | 1.25 |
| 15% | 0.7896 | 0.8343 | 6.29 | 4.62 |
| 30% | 0.6657 | 0.7184 | 12.06 | 8.97 |

At the 30% false-edge rate, revision reduced mean false-positive impact nodes from 12.06 to 8.97 (about 25.6% fewer), while mean impact precision rose from 0.6657 to 0.7184. Mean recall also fell from 0.6520 to 0.6271: removing a false edge can remove an accidental candidate-graph route to a truly affected node whose actual dependency path was itself missed. This is a graph-level interaction, not evidence that the false edge was genuine.

## Interpretation
1. **False links inflate impact boundaries.** RAW precision falls as false-edge injection increases.
2. **Partial audit helps precision, but does not solve missing dependencies.** REVISED removes audited false edges and improves precision relative to RAW, but recall remains limited by undetected true edges.
3. **A strict evidence threshold is conservative.** TRUST has the highest precision overall but much lower recall because it discards some true edges with weak scores.
4. **Revision has a precision–recall trade-off.** Removing a false edge may also remove an accidental alternate route to a truly affected node in an incomplete candidate graph. Therefore, impact precision and recall must be reported together.
5. **Unknown is not false.** REVISED keeps unaudited links provisionally rather than treating lack of audit as proof of absence.

## Status
**SUPPORTED within this synthetic DAG model; REQUIRES REPLICATION.** Partial auditing improves precision over the raw candidate map on average, but does not recover missing true dependencies. The experiment does not establish autonomous discovery or reliable real-world dependency inference.

## Next test
Introduce noisy audits, non-random audit selection, and cyclic strongly connected components. Test whether the system can represent unresolved edges explicitly and widen its recomputation boundary when evidence is insufficient.
