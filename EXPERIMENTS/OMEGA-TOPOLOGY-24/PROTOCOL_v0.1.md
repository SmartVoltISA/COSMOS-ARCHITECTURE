# Ω-Topology-24 — Adversarial collusion, identity mimicry, and audit adaptation

## Status
Executed locally and repeated in a separate process. The result CSV, summary CSV, and paired-comparison CSV were byte-identical across the two runs.

## Question
Can a system distinguish independent evidence from coordinated false reports when adversarial sources can claim separate identities and adapt to audit coverage?

## Model
- 120 binary claims with simulator-known ground truth.
- 8 honest sources; each reports on a claim with probability 0.68 and has 0.79 probability of reporting its true value.
- 8 adversarial sources.
- 60 deterministic seed sets per condition.
- 30 randomly selected claims receive an external audit; audit accuracy is 0.92.
- Four conditions: baseline; coordinated false reports on 35% of claims; same collusion with separate fake root IDs; and adaptive collusion that avoids claims selected for audit.
- Four aggregation methods: equal vote count; claimed-root deduplication; clustering by source-report similarity; audit-derived source reweighting.

## Operational definitions
- Similarity clustering joins two sources when they share at least 8 reported claims and agree on at least 82% of those claims.
- Claimed-root deduplication counts each claimed root once per claim, using the sign of the mean report within that root.
- Audit reweighting estimates source trust from audited claims using max(0.05, 2*accuracy-1), with a 0.25 default for sources without audited overlap; an audited claim also receives an additional 3x audit vote.
- The adaptive adversary is given knowledge of the selected audit set and suppresses coordinated false reports on those claims. This is an intentionally strong, oracle-informed adversary, not a learned adaptation process.

## Metrics
Primary: accuracy across all 120 claims.
Secondary: accuracy on audited and unaudited claims; number of reports.
Paired bootstrap: 10,000 resamples over the 60 paired seeds; percentile 95% intervals.

## Reproducibility
- Script: MODELS/omega_topology_24.py
- Results: RESULTS/OMEGA-TOPOLOGY-24-RESULT_v0.1.md
- Data: EXPERIMENTS/OMEGA-TOPOLOGY-24/
- Local script SHA-256: 6986e0fffc99ca49e9c56c7221012956152dbd3af1f217ae5d23d908fc5333da
- Results CSV SHA-256: 24bcf48ab98ddf38dc60c2f059fbfac86eeab9152ccdc2b7f2197d0e5140a691
- Summary CSV SHA-256: 377a9d485a7ae3c5a24fbde1c09d55b8b92cd6ccd98d97eb9fc4e2ff342d1215
- Paired CSV SHA-256: ebbd584044c0335ad9fefa07c00b1eff8da52c22ad30ded0918557fe6c5c54b1

## Limitations
Synthetic binary-claim environment; truth is known to the simulator. The adversary is coordinated by construction. The similarity threshold is fixed and tested on the same simulated environment. Audit selection is random and, in the adaptive condition, adversary knowledge of that selection is supplied directly. No real-world source graph, strategic deception costs, partial source compromise, concept drift, or multi-round online learning is modeled. This is a mechanism test, not evidence that a real system can reliably detect collusion.
