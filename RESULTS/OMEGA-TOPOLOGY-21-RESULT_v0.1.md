# Ω-Topology-21 — Exploratory result v0.1

## Execution and reproducibility
The exact saved Python model was executed twice in separate processes with 100 seeds per condition. Both executions produced byte-identical CSV output (SHA-256: `ed936a26d19c2a0b2181456211199aad37e7193979cd1e8d067582f4e1253d40`). Total: 1,200 runs.

## Mean results

| Evidence condition | Method | Accuracy among resolved | Coverage | Conflict | Unknown | False resolved claims |
|---|---|---:|---:|---:|---:|---:|
| Low | BOOLEAN | 91.48% | 100.00% | 0.00% | 0.00% | 8.52 |
| Low | KLEENE3 | 99.52% | 82.05% | 0.00% | 17.95% | 0.41 |
| Low | BELNAP4 | 99.50% | 84.26% | 15.30% | 0.44% | 0.43 |
| Low | BELNAP4_SCC | 99.50% | 84.26% | 15.30% | 0.44% | 0.43 |
| Medium | BOOLEAN | 73.31% | 100.00% | 0.00% | 0.00% | 26.69 |
| Medium | KLEENE3 | 97.49% | 54.99% | 0.00% | 45.01% | 1.41 |
| Medium | BELNAP4 | 97.11% | 61.34% | 37.95% | 0.71% | 1.79 |
| Medium | BELNAP4_SCC | 97.11% | 61.34% | 37.95% | 0.71% | 1.79 |
| High | BOOLEAN | 66.10% | 100.00% | 0.00% | 0.00% | 33.90 |
| High | KLEENE3 | 92.97% | 38.92% | 0.00% | 61.08% | 2.63 |
| High | BELNAP4 | 92.05% | 53.35% | 45.03% | 1.62% | 4.15 |
| High | BELNAP4_SCC | 92.05% | 53.35% | 45.03% | 1.62% | 4.15 |

## Findings

1. **Forcing Boolean answers is brittle under noisy evidence.** Accuracy among resolved claims falls from 91.48% under low noise to 66.10% under high noise. Because Boolean mode resolves everything, it hides uncertainty rather than representing it.
2. **Kleene 3-valued logic is conservative.** It retains high conditional accuracy, but coverage falls to 38.92% in the high-noise condition. It cannot distinguish contradictory evidence from absence of evidence: both become UNKNOWN.
3. **Belnap 4-valued logic preserves a distinct conflict state.** Under high noise it resolves 53.35% of claims, compared with 38.92% for Kleene, while separately marking 45.03% as CONFLICT and 1.62% as UNKNOWN. Accuracy among resolved claims is 92.05%.
4. **SCC scheduling did not change the answer.** BELNAP4 and BELNAP4_SCC produced identical classifications in all tested cases. This is expected for the same monotone operators and least fixed point. The SCC method is not evidence of a better reasoning policy; it is an alternative computation schedule.
5. **Accuracy must not be read alone.** The methods trade coverage against abstention and conflict preservation. A system should expose all three: accuracy, coverage, and unresolved/conflict proportions.

## Status
**SUPPORTED within this synthetic monotone model; REQUIRES REPLICATION under richer rule semantics.** Four-valued representation preserved contradictory evidence instead of silently collapsing it. This does not establish general reasoning ability or correctness in arbitrary cyclic knowledge graphs.

## Architectural consequence
Keep TRUE, FALSE, UNKNOWN, and CONFLICT distinct in the evidence layer. Do not force UNKNOWN or CONFLICT into a Boolean decision merely to make downstream computation proceed. A downstream consumer may choose a policy, but the evidence record should retain the original state and provenance.

## Next experiment
Ω-Topology-22 should introduce non-monotone rules, explicit negation, changing facts over time, and provenance-aware conflict resolution. Test whether four-valued fixed points remain stable and whether local revisions can be made without contaminating unaffected components.
