# Ω-Topology-22 — Protocol v0.1

**Status:** exploratory synthetic computational test; 80 seeds × 3 conditions × 3 revision policies = 720 runs. Exact saved model executed twice; outputs byte-identical.

## Question
How do explicit negation, cyclic rules, temporal changes, delayed audits, and source provenance affect belief revision?

## Model
- 24 base facts and 72 derived claims.
- Derived rules combine AND premises with OR alternatives; 20% of premises use explicit negation.
- Seven bidirectional dependency injections create cyclic rules.
- Evidence is represented as Belnap pairs: TRUE, FALSE, UNKNOWN, CONFLICT.
- Four-valued fixed-point iteration starts derived nodes at UNKNOWN.
- Base facts change at tick 5. The system is evaluated at fixed decision time, tick 8. Audits arrive at tick 5 + delay and may be wrong.

## Conditions
| Changed base facts | Audit error | Audit delay | Available at decision tick 8? |
|---:|---:|---:|---|
| 10% | 5% | 1 | Yes |
| 25% | 15% | 3 | Yes |
| 40% | 25% | 6 | No |

## Revision policies
- NO_REVISION: retain all original evidence.
- REPLACE_SOURCE: replace all evidence for an audited base fact with the single audit report, if it has arrived by tick 8.
- PROVENANCE: replace only the audited source S0 record; preserve other independent source reports and aggregate their positive/negative support, if the audit has arrived by tick 8.

## Metrics
State mismatches against clean-evidence oracle; impact boundary precision and recall; collateral mismatches outside descendants of changed base facts; UNKNOWN and CONFLICT counts; fixed-point convergence and iteration count.

## Limitations
Synthetic monotone four-valued operators with explicit negation; source model is simplified. PROVENANCE assumes the audit corrects source S0, not all sources. Audit error remains nonzero. The oracle has clean current base facts; derived claims use the same four-valued semantics. Fixed decision time makes the longest-delay audit unavailable. Results are conditional on this model and do not establish general truth discovery.
