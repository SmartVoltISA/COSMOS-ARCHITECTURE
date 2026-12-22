# Ω-Topology-15 — Protocol v0.1

**Status:** exploratory; recorded with the first run, not independently preregistered.

## Question
How should a knowledge graph behave when evidence is unknown or conflicting and dependency cycles are present? Does forcing unknown values to true or false increase apparent coverage at the cost of correctness?

## Synthetic environment
- 30 base propositions and 100 derived propositions.
- Each derived proposition has 1–2 alternative support rules; each rule has 1–2 parent propositions.
- 12 bidirectional dependency links are injected between randomly selected derived propositions.
- Latent truth is generated from base truth and support rules; base truth prior is 72%.
- Base evidence: 60% receives a correct explicit T/F observation; 22% is U; 18% is C.
- 100 paired seeds (151000–151099), four inference policies per seed; 400 runs.

## Logic
Statuses: T=true, F=false, U=unknown, C=conflict.
- AND: F dominates; otherwise C dominates; all T yields T; otherwise U.
- OR: T dominates; otherwise C dominates; all F yields F; otherwise U.

## Conditions
1. optimistic: replace U with T during inference.
2. pessimistic: replace U with F during inference.
3. kleene: preserve U and C using the operators above.
4. grounded: same operational semantics as kleene; retained as a conceptual baseline, not an independent algorithm.

## Metrics
Accuracy among resolved propositions versus latent synthetic truth; coverage; incorrect resolved count; U and C counts; derived status counts; cyclic node count and cyclic unknown count.

## Null hypotheses
- H0a: preserving U does not improve accuracy over optimistic completion.
- H0b: preserving U does not improve accuracy over pessimistic completion.
- H0c: preserving U does not reduce coverage relative to forced completion.
- H0d: cycles cannot remain unresolved under conservative semantics.

## Limitations
The latent truth is known only to the evaluator. Conflict is explicit; source credibility and temporal provenance are not modelled. Injected cycles are bidirectional dependency links. No external evidence update or cycle-breaking intervention is tested. Kleene and grounded conditions are operationally identical in this implementation.
