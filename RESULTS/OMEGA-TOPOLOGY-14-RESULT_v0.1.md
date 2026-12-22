# Ω-Topology-14 — Exploratory result v0.1

## Execution
The saved Python script was run directly: 100 paired seeds × 4 conditions = 400 runs. Each graph contained 36 base facts and 120 derived claims. An external audit revealed 60% of false base facts.

## Mean results per seed

| Condition | False accepted | True retained | False derived accepted | True derived retained | True collateral removed | False descendants left |
|---|---:|---:|---:|---:|---:|---:|
| none | 19.91 | 136.09 | 11.98 | 108.02 | 0.00 | 8.75 |
| direct | 15.56 | 136.09 | 11.98 | 108.02 | 0.00 | 8.75 |
| cascade | 6.81 | 66.90 | 3.23 | 38.83 | 69.19 | 0.00 |
| recompute | 9.90 | 136.09 | 6.32 | 108.02 | 0.00 | 3.09 |

## Paired bootstrap comparisons (100 seeds; 95% intervals)
- Recompute − direct, false accepted: −5.66 claims; CI −6.44 to −4.92.
- Recompute − none, false accepted: −10.01 claims; CI −10.92 to −9.15.
- Recompute − direct, false descendants left: −5.66; CI −6.45 to −4.92.
- Cascade − recompute, true collateral removed: +69.19; CI +66.41 to +71.87.
- Recompute − cascade, true derived retained: +69.19; CI +66.47 to +71.87.

## Interpretation
1. Direct-only retraction removes the audited base errors but leaves their dependent false conclusions accepted.
2. Blanket cascade removes every descendant of an audited error. It eliminates false descendants in this model, but also discards many true conclusions that have an independent valid derivation.
3. Dependency-aware recomputation reduces false accepted conclusions versus direct-only retraction while preserving all true conclusions that remain derivable through accepted support rules.
4. Recompute still leaves false claims: not all false base facts were audited, and some false conclusions can depend on those still-unresolved premises. This is expected and should remain visible as uncertainty, not be silently promoted to truth.

## Status
**SUPPORTED within this synthetic model:** dependency-aware recomputation is a better trade-off than either direct-only retraction or blanket descendant deletion for the generated DAGs.

**NOT ESTABLISHED:** autonomous detection of false premises, semantic validity of real-world derivations, robustness to correlated alternative evidence, cycles, or incomplete dependency records.

## Next test
Introduce uncertain and conflicting premises, partial audit reliability, correlated support rules, and cycles handled through explicit fixed-point semantics. Compare provenance-aware revision against naive confidence propagation. Freeze the protocol before running confirmatory replications.
