# Ω-Topology-14 — Protocol v0.1

**Status:** exploratory simulation; protocol and results were produced in the same research cycle, not independently preregistered.

## Question
When an audited base fact is found false, which revision strategy best removes dependent false conclusions while preserving true conclusions supported through independent alternative derivations?

## Model
- Directed acyclic dependency graph.
- 36 base facts; each is initially accepted, with ground truth assigned independently at generation (approximately 22% false).
- 120 derived claims, generated in topological order.
- Each derived claim has 1–3 alternative support rules; each rule requires 1–2 parent claims jointly (AND within a rule, OR across rules).
- A derived claim's ground truth is true if at least one support rule consists entirely of true parents.
- 100 paired seeds: 141000–141099.
- An external audit reveals 60% of false base facts per seed. It does not reveal un-audited base facts or derived-claim truth.

## Conditions
1. **none:** retain all accepted claims.
2. **direct:** retract audited false base facts only.
3. **cascade:** retract audited base facts and every descendant in the dependency graph, regardless of alternative support.
4. **recompute:** retract audited false base facts, then traverse derived claims topologically. Retain a derived claim if at least one complete support rule has all premises still accepted.

## Metrics
- Number of false claims still accepted.
- Number of true claims retained.
- False derived claims still accepted.
- True derived claims retained.
- True descendants removed unnecessarily (collateral loss).
- False descendants left accepted.
- Total accepted claims.

## Null hypotheses
- H0a: dependency-aware recomputation does not reduce false accepted claims compared with direct-only retraction.
- H0b: recomputation does not preserve more true derived claims than blanket cascade.
- H0c: recomputation does not reduce false dependent conclusions compared with direct-only retraction.

## Limitations
- This is a synthetic logical dependency model, not a real-world knowledge base or language model.
- The audit is an external trusted intervention; autonomous contradiction detection is not tested.
- Ground truth is available to the evaluator only, not to the revision algorithms.
- Alternative derivations are generated randomly; semantic equivalence and correlated evidence are not modelled.
- One graph size and one false-base rate are used for the primary run.
- Recompute assumes support rules are correctly recorded and the dependency graph is acyclic.
