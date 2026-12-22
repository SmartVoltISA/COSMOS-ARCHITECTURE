# Ω-Topology-13 — Exploratory result v0.1

## Execution
Saved Python model directly executed: 60 seeds, 120 ticks each, 20 sources, 24 receivers.

## Mean results
| Metric | Raw | Quorum | Diversity | Revisable |
|---|---:|---:|---:|---:|
| False accepted before audit | 235.10 | 239.88 | 75.83 | 237.90 |
| False accepted at end | 181.22 | 233.70 | 145.98 | 142.68 |
| True accepted at end | 239.93 | 240.00 | 240.00 | 239.95 |
| Audited false claims still accepted | 37.28 | 89.70 | 2.13 | 0.00 |
| Explicit retractions | 94.08 | 95.97 | 30.38 | 95.22 |

## Interpretation
1. Identity quorum did not resist collusion: six coordinated identities satisfy the three-source threshold. Counting identities is not equivalent to counting independent evidence.
2. Receiver-local source-similarity clustering reduced pre-audit false acceptance from about 240 to about 76 receiver-claim acceptances. It also reduced retention of audited false claims to about 2.13, but did not eliminate unaudited false claims.
3. Revisable trust weighting retained zero audited false claims on average while preserving nearly all true accepted claims. This depends on an external audit and a rule that penalizes sources associated with disproven claims.
4. Raw accumulation and identity quorum were poor at revising accepted beliefs.
5. The result supports the importance of provenance, source dependence, and explicit revision; it does not show autonomous truth discovery.

## Status
**SUPPORTED within this simulation:** identity count alone is insufficient against coordinated sources; explicit correction plus provenance-sensitive trust can retract audited errors.
**UNRESOLVED:** generalization to less structured adversaries and discovery of reliable corrections without an external oracle.
