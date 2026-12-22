# Ω-Topology-19 — Protocol v0.1

**Status:** exploratory computational experiment. The protocol and first run are produced in one research cycle; independent replication is required.

## Question
How do missed true dependencies and injected false dependencies affect impact-boundary detection? Can partial audits improve the map without silently treating unverified links as absent?

## Model
- Directed acyclic graph: 32 base nodes and 120 derived nodes.
- Each derived node has 1–3 incoming dependency edges from earlier nodes.
- Three base nodes are flipped in each run.
- Ground-truth impact is the complete set of descendants in the true graph.
- 40 graph seeds; 3 true-edge detection probabilities (0.50, 0.75, 0.95); 3 false-edge injection rates (0.05, 0.15, 0.30); 4 methods = 1,440 method rows.

## Candidate-map construction
- Each true dependency edge is independently observed with the selected detection probability.
- False candidate edges are injected at the selected rate relative to the number of true edges.
- Candidate scores are imperfect: true edges tend to score higher than false edges, but distributions overlap.
- A random 25% of candidate edges is audited. In this synthetic experiment the audit label is exact.

## Methods
- FULL: ground-truth impact oracle, used only as the reference.
- RAW: propagate through every candidate edge.
- TRUST: propagate only through candidates with evidence score at least 2.
- REVISED: preserve unaudited candidates provisionally and remove audited false candidates. Audited true candidates remain.

## Metrics
- Impact recall = correctly identified affected nodes / all truly affected nodes.
- Impact precision = correctly identified affected nodes / all predicted affected nodes.
- False positives and false negatives in the impact set.
- Edge recall and number of false candidate edges retained.

## Hypotheses
- H1: increasing true-edge detection improves impact recall.
- H2: increasing false-edge injection reduces impact precision for RAW.
- H3: partial audit revision improves impact precision relative to RAW.
- H4: thresholding increases precision but may reduce recall.

## Limitations
- DAG only; no cyclic dependencies.
- Candidate false edges are constrained to preserve topological order.
- Audit is random and perfectly accurate; real-world audit may be noisy or biased.
- The graph is synthetic and the simulator knows the true graph; this does not test autonomous discovery of hidden dependencies.
- The three-base perturbation is fixed in size.
- Results are averages across 40 seeds; no independent replication or external empirical data.
