# Ω-Topology-13 — Protocol v0.1

**Status:** exploratory; protocol and first run were prepared in the same research cycle, not independently preregistered.

## Question
Can a distributed evidence system resist coordinated false claims, infer dependence between sources, and retract accepted information after an authoritative correction?

## Model
- 20 reporting sources, 24 receiving agents, 10 true and 10 false candidate relations.
- Six coordinated sources claim the same ten false relations. Fourteen honest sources claim heterogeneous subsets of the ten true relations.
- 120 ticks; 60 seeds (131000–131059).
- A source reaches a randomly selected receiver with probability 0.78; each claim is included with probability 0.92.
- Repeated reports count repeatedly for raw accumulation; quorum counts distinct identities.
- Each receiver estimates source similarity from its own accumulated received claim history. Jaccard similarity >=0.75 places sources in one evidence cluster.
- At tick 80, an external audit identifies four false relations. Receivers retract these claims and reduce reliability of sources that asserted them by 0.30 (floor 0.05).

## Conditions
1. Raw: accept at total message count >=8.
2. Quorum: accept at >=3 distinct source identities.
3. Diversity: accept at >=2 locally inferred source clusters.
4. Revisable: accept at reliability-weighted evidence >=1.6.

## Metrics
False accepted claims before audit; false claims remaining at end; true accepted claims at end; audited false claims still accepted; explicit retractions.

## Null hypotheses
- H0a: source-diversity clustering does not reduce coordinated false acceptance versus identity quorum.
- H0b: revisable trust weighting does not reduce audited false-claim retention versus raw accumulation.
- H0c: safeguards do not preserve true accepted claims as well as raw accumulation.

## Limitations
- Adversaries and honest sources have deliberately structured behaviors.
- Audit truth is externally supplied; autonomous truth discovery is not tested.
- Source similarity uses receiver-local history but may merge honest sources with overlapping behavior.
- Four of ten false claims are audited; six remain unaudited.
- One parameter point; threshold tuning and independent replication are needed.
- This is evidence aggregation, not a complete graph topology or autonomous-agent experiment.
