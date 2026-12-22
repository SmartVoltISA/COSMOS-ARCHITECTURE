# Ω-Topology-24 — Result v0.1

## Outcome
**SUPPORTED within this synthetic model:** report-counting and claimed-root deduplication are vulnerable to coordinated false reporting when adversaries can mint separate claimed identities. Similarity clustering substantially mitigates the attack in the tested conditions. Audit-based reweighting helps in ordinary collusion but is less robust when the adversary knows the audit set and shifts its attacks to unaudited claims.

## Mean accuracy (60 seeds per condition)
| Condition | COUNT | Claimed-root dedup | Pattern clustering | Audit reweight |
|---|---:|---:|---:|---:|
| Baseline | 92.53% | 93.00% | 91.86% | 91.67% |
| Collusion | 61.17% | 89.96% | 89.83% | 90.46% |
| Identity mimicry | 61.17% | 61.17% | 90.07% | 90.38% |
| Adaptive after audit | 69.21% | 69.21% | 90.65% | 73.25% |

## Key comparisons
- Under collusion, pattern clustering exceeds COUNT by 28.67 percentage points; paired bootstrap 95% CI: +28.15 to +29.17 pp.
- Under identity mimicry, pattern clustering exceeds claimed-root dedup by 28.90 pp; 95% CI: +28.26 to +29.54 pp.
- Under adaptive attack, pattern clustering exceeds audit reweighting by 17.40 pp (difference from paired means); the pairwise table includes the full comparison against COUNT and claimed-root dedup.
- In baseline, pattern clustering is slightly worse than COUNT (−0.67 pp), showing a false-positive/over-grouping cost even without collusion.

## Interpretation
1. A source's declared identity is not proof of independence.
2. Counting reports as votes allows coordinated sources to amplify one false claim.
3. Provenance deduplication only works when provenance labels cannot be cheaply forged.
4. Similarity across report histories can expose coordinated behavior despite fake identities, but it risks grouping genuinely independent sources that happen to agree.
5. Audit-derived trust is useful only if audits are representative or unpredictable. An adversary who knows the audit set can route deception toward unaudited claims.

## Decision
Retain provenance as one evidence dimension, not as a standalone trust guarantee. Test source-dependence signals, temporal behavior, and independent verification together. Similarity clustering should remain a candidate detector, not a truth oracle.

## Required next tests
- False-positive rate when independent honest sources naturally share beliefs.
- Partial collusion and collusion that deliberately injects disagreement to evade clustering.
- Hidden or rotating audit schedules.
- Adaptive adversary that learns the detector's clustering threshold.
- Calibration and uncertainty of source reliability rather than point estimates.
- Multi-round revision after source compromise is discovered.

## Caveat
This is a synthetic mechanism test. It does not establish real-world collusion detection or general intelligence. The adaptive condition gives the adversary direct knowledge of the audit set, so it is a deliberately strong stress test rather than a realistic online-learning implementation.
