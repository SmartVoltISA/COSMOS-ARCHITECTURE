#!/usr/bin/env python3
"""Ω-Topology-17: impact-boundary detection and incremental dependency recomputation.

A DAG of base facts and derived claims is perturbed. Compare:
- full: recompute every derived node;
- local: recompute exactly the descendants of changed base facts;
- radius2: deliberately limited propagation, a negative control expected to
  miss effects travelling beyond two dependency edges.
Requires Python 3, numpy, pandas, networkx.
"""
import argparse
import numpy as np
import pandas as pd
import networkx as nx

def make_case(seed, n_base=40, n_derived=180):
    rng=np.random.default_rng(seed)
    graph=nx.DiGraph()
    bases=[f"B{i}" for i in range(n_base)]
    base_values={node:bool(rng.integers(2)) for node in bases}
    graph.add_nodes_from(bases)
    rules={}
    available=bases[:]
    for index in range(n_derived):
        node=f"D{index}"
        alternatives=[]
        for _ in range(int(rng.integers(1,4))):
            width=int(rng.integers(1,3))
            parents=list(rng.choice(available,size=min(width,len(available)),replace=False))
            alternatives.append(tuple(parents))
            for parent in parents:
                graph.add_edge(parent,node)
        rules[node]=alternatives
        graph.add_node(node)
        available.append(node)
    topo=list(nx.topological_sort(graph))
    return graph,bases,base_values,rules,topo

def evaluate(node,rules,values):
    return any(all(values.get(parent,False) for parent in rule)
               for rule in rules[node])

def recompute_all(bases,base_values,rules,topo):
    values=dict(base_values)
    for node in topo:
        if node not in base_values:
            values[node]=evaluate(node,rules,values)
    return values

def choose_changes(seed,scenario,graph,bases,base_values):
    rng=np.random.default_rng(seed+777)
    if scenario=="local":
        changed=[str(rng.choice(bases))]
    elif scenario=="cluster":
        overlaps=[]
        descendants={node:nx.descendants(graph,node) for node in bases}
        for i,a in enumerate(bases):
            for b in bases[i+1:]:
                overlap=len(descendants[a]&descendants[b])
                if overlap>=5:
                    overlaps.append((overlap,a,b))
        if overlaps:
            overlaps.sort(reverse=True)
            changed=[overlaps[0][1],overlaps[0][2]]
            extra=[node for node in bases if node not in changed and
                   len(descendants[node]&(descendants[changed[0]]|descendants[changed[1]]))>=3]
            if extra: changed.append(extra[0])
        else:
            changed=list(rng.choice(bases,size=3,replace=False))
    elif scenario=="global":
        changed=list(rng.choice(bases,size=max(2,len(bases)//4),replace=False))
    else:
        raise ValueError(scenario)
    new_base=dict(base_values)
    for node in changed:
        new_base[node]=not new_base[node]
    return changed,new_base

def run(seed,scenario,method):
    graph,bases,base_values,rules,topo=make_case(seed)
    before=recompute_all(bases,base_values,rules,topo)
    changed,new_base=choose_changes(seed,scenario,graph,bases,base_values)
    reference=recompute_all(bases,new_base,rules,topo)
    affected=set()
    for node in changed:
        affected.update(nx.descendants(graph,node))
    if method=="full":
        result=reference.copy()
        recomputed=len(rules)
    elif method=="local":
        result=dict(before)
        result.update(new_base)
        for node in topo:
            if node in affected:
                result[node]=evaluate(node,rules,result)
        recomputed=len(affected)
    elif method=="radius2":
        result=dict(before)
        result.update(new_base)
        limited=set()
        for node in changed:
            first=set(graph.successors(node))
            second=set()
            for child in first:
                second.update(graph.successors(child))
            limited.update(first|second)
        for node in topo:
            if node in limited and node in rules:
                result[node]=evaluate(node,rules,result)
        recomputed=len([node for node in limited if node in rules])
    else:
        raise ValueError(method)
    mismatches=[node for node in reference if result.get(node)!=reference[node]]
    stale_affected=sum(1 for node in affected if result.get(node)!=reference[node])
    unaffected_derived=[node for node in rules if node not in affected]
    unintended=sum(1 for node in unaffected_derived if result.get(node)!=before.get(node))
    return {
        "seed":seed,"scenario":scenario,"method":method,
        "changed_bases":len(changed),"total_derived":len(rules),
        "affected_derived":len(affected),"recomputed":recomputed,
        "mismatches":len(mismatches),"stale_affected":stale_affected,
        "unaffected_derived_changes":unintended,
    }

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--replicates",type=int,default=100)
    parser.add_argument("--output",default="omega_topology_17_results.csv")
    args=parser.parse_args()
    rows=[run(seed,scenario,method)
          for seed in range(171000,171000+args.replicates)
          for scenario in ("local","cluster","global")
          for method in ("full","local","radius2")]
    frame=pd.DataFrame(rows)
    frame.to_csv(args.output,index=False)
    cols=["changed_bases","affected_derived","recomputed","mismatches",
          "stale_affected","unaffected_derived_changes"]
    print(frame.groupby(["scenario","method"])[cols].mean().round(4).to_string())
    print(f"Runs: {len(frame)}; seeds={args.replicates}; base=40; derived=180")
if __name__=="__main__":
    main()
