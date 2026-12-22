#!/usr/bin/env python3
"""Ω-Topology-14: dependency-aware belief revision in a directed acyclic graph.

Exploratory simulation. An external audit reveals a subset of false base facts.
Compare no revision, direct-only retraction, blanket descendant cascade, and
dependency-aware recomputation from remaining accepted support sets.
Requires Python 3, numpy, pandas, networkx.
"""
import argparse
import numpy as np
import pandas as pd
import networkx as nx

def build_case(seed, n_base=36, n_derived=120, audit_fraction=0.60):
    rng=np.random.default_rng(seed)
    graph=nx.DiGraph()
    base=[f"B{i}" for i in range(n_base)]
    truth={node: bool(rng.random()>0.22) for node in base}
    for node in base:
        graph.add_node(node,kind="base")
    supports={}
    available=base[:]
    for j in range(n_derived):
        child=f"D{j}"
        rules=[]
        for _ in range(int(rng.integers(1,4))):
            k=int(rng.integers(1,3))
            parents=list(rng.choice(available,size=min(k,len(available)),replace=False))
            rules.append(tuple(parents))
            for parent in parents:
                graph.add_edge(parent,child)
        supports[child]=rules
        truth[child]=any(all(truth[parent] for parent in rule) for rule in rules)
        graph.add_node(child,kind="derived")
        available.append(child)
    false_bases=[node for node in base if not truth[node]]
    audit_n=max(1,int(len(false_bases)*audit_fraction)) if false_bases else 0
    audited=set(rng.choice(false_bases,size=audit_n,replace=False).tolist()) if audit_n else set()
    return graph,base,supports,truth,audited

def run(seed, mode, n_base=36, n_derived=120, audit_fraction=0.60):
    graph,base,supports,truth,audited=build_case(seed,n_base,n_derived,audit_fraction)
    accepted=set(graph.nodes)
    descendants=set()
    for node in audited:
        descendants.update(nx.descendants(graph,node))
    if mode=="none":
        pass
    elif mode=="direct":
        accepted.difference_update(audited)
    elif mode=="cascade":
        accepted.difference_update(audited|descendants)
    elif mode=="recompute":
        accepted.difference_update(audited)
        for node in nx.topological_sort(graph):
            if node in base:
                continue
            if any(all(parent in accepted for parent in rule)
                   for rule in supports[node]):
                accepted.add(node)
            else:
                accepted.discard(node)
    else:
        raise ValueError(mode)
    derived=[node for node in truth if node not in base]
    removed_descendants=descendants-accepted
    return {
        "seed":seed,"mode":mode,
        "false_accepted":sum(1 for node in accepted if not truth[node]),
        "true_accepted":sum(1 for node in accepted if truth[node]),
        "false_derived_accepted":sum(1 for node in derived if node in accepted and not truth[node]),
        "true_derived_retained":sum(1 for node in derived if node in accepted and truth[node]),
        "true_collateral_removed":sum(1 for node in removed_descendants if truth[node]),
        "false_descendants_left":sum(1 for node in descendants if node in accepted and not truth[node]),
        "accepted_total":len(accepted),"audited_bases":len(audited),
        "false_total":sum(1 for node in truth if not truth[node]),
        "true_total":sum(1 for node in truth if truth[node]),
        "false_derived_total":sum(1 for node in derived if not truth[node]),
        "true_derived_total":sum(1 for node in derived if truth[node]),
    }

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--replicates",type=int,default=100)
    parser.add_argument("--output",default="omega_topology_14_results.csv")
    parser.add_argument("--audit-fraction",type=float,default=0.60)
    args=parser.parse_args()
    rows=[]
    for seed in range(141000,141000+args.replicates):
        for mode in ("none","direct","cascade","recompute"):
            rows.append(run(seed,mode,audit_fraction=args.audit_fraction))
    frame=pd.DataFrame(rows)
    frame.to_csv(args.output,index=False)
    cols=["false_accepted","true_accepted","false_derived_accepted",
          "true_derived_retained","true_collateral_removed",
          "false_descendants_left","accepted_total"]
    print(frame.groupby("mode")[cols].mean().round(3).to_string())
    print(f"Runs: {len(frame)}; paired seeds: {args.replicates}; "
          f"base facts=36; derived claims=120; audit fraction={args.audit_fraction}")
if __name__=="__main__":
    main()
