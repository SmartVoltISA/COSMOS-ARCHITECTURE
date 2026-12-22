# Ω-Topology-22 — Protocol v0.1

**Status:** exploratory synthetic computational test; 80 paired seeds × 3 conditions × 3 revision policies = 720 runs.

## Question
How do explicit negation, cyclic rules, temporal changes, delayed audits, and source provenance affect belief revision?

## Model
- 24 base facts and 72 derived claims.
- Derived rules combine AND premises with OR alternatives; 20% of premises use explicit negation.
- Seven bidirectional dependency injections create cyclic rules.
- Evidence is represented as Belnap pairs: TRUE, FALSE, UNKNOWN, CONFLICT.
- Four-valued fixed-point iteration starts derived nodes at UNKNOWN.
- At a later time, a subset of base facts changes. Audit reports arrive after a configured delay and may be wrong.

## Conditions
| Changed base facts | Audit error | Delay |
|---:|---:|---:|
| 10% | 5% | 1 tick |
| 25% | 15% | 3 ticks |
| 40% | 25% | 6 ticks |

## Revision policies
- NO_REVISION: retain all original evidence.
- REPLACE_SOURCE: replace all evidence for an audited base fact with the single audit report.
- PROVENANCE: replace only the audited source S0 record; preserve other independent source reports and aggregate their positive/negative support.

## Metrics
- State mismatches against clean-evidence oracle.
- Impact boundary precision and recall.
- Collateral mismatches outside the graph descendants of changed base facts.
- UNKNOWN and CONFLICT counts.
- Fixed-point convergence and iteration count.

## Limitations
Synthetic monotone four-valued operators with explicit negation; the evidence source model is simplified. The PROVENANCE policy assumes the audit is a correction to source S0, not a universal adjudication of all sources. The audit error probability remains nonzero. The oracle has clean current base facts, while derived claims are evaluated using the same four-valued semantics. Results are conditional on this model and do not establish general truth discovery.
