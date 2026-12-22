# Ω-Topology-23 — Protocol v0.1

**Status:** exploratory synthetic computational test; 60 seeds per condition; 720 runs total. Not independently preregistered.

## Question
Can an inference system distinguish independent corroboration from copied reports, while accounting for source reliability drift, evidence age, and authoritative corrections?

## Model
- 120 binary claims with simulator-known ground truth.
- 12 independent root sources; 36 downstream/copy-capable sources.
- Root reliability sampled from 0.56–0.78.
- Downstream sources sometimes copy an existing report from a parent root. A copied report retains the parent's provenance root; independently generated reports receive a distinct provenance ID.
- Reliability can deteriorate over time.
- 25% of claims receive an audit. Audit accuracy varies by condition.
- 60 seeds × 4 conditions × 3 methods = 720 runs.

## Conditions
| Condition | Copy probability | Reliability drift | Age decay | Audit accuracy |
|---|---:|---:|---:|---:|
| Baseline | 0.00 | 0.00 | 0.00 | 95% |
| Copying | 0.60 | 0.00 | 0.00 | 95% |
| Copy + drift | 0.60 | 0.25 | 0.08 | 95% |
| Adverse | 0.80 | 0.35 | 0.15 | 75% |

Actual copied-report fraction is measured separately; it is lower than copy probability because a copy requires both an existing parent report and a downstream reporting event.

## Methods
- COUNT: every report contributes one equal vote; audit adds one vote.
- ROOT_DEDUP: keep latest report per provenance root; audit is another vote.
- WEIGHTED_PROVENANCE: keep latest report per root; weight by estimated reliability and exponential age decay; audit receives a separate high weight.

## Metrics
Overall accuracy, accuracy on audited and unaudited claims, report volume, and realized copied-report fraction.

## Limitations
Synthetic binary claims and simplified source network. The weighted method is given source reliability estimates; real systems must estimate them with uncertainty. Audits are not infallible. ROOT_DEDUP is a simple baseline, not a complete causal provenance model. This tests source dependence and revision policy, not general truth discovery.
