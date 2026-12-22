#!/usr/bin/env python3
"""Ω-Topology-15: three-valued reasoning with unknowns and cyclic dependencies."""
import argparse
import numpy as np
import pandas as pd
import networkx as nx

def make_case(seed,n_base=30,n_derived=100,n_cycles=12):
    rng=np.random.default_rng(seed); base=[f"B{i}" for i in range(n_base)]
    latent={b:bool(rng.random()<.72) for b in base}; observed={}
    for b in base:
        x=rng.random()
        observed[b]=("T" if latent[b] else "F") if x<.60 else ("U" if x<.82 else "C")
    graph=nx.DiGraph(); graph.add_nodes_from(base); rules={}; available=base[:]
    for j in range(n_derived):
        child=f"D{j}"; rr=[]
        for _ in range(int(rng.integers(1,3))):
            parents=list(rng.choice(available,size=min(int(rng.integers(1,3)),len(available)),replace=False))
            rr.append(tuple(parents))
            for p in parents: graph.add_edge(p,child)
        rules[child]=rr; latent[child]=any(all(latent[p] for p in r) for r in rr)
        graph.add_node(child); available.append(child)
    derived=list(rules); cycles=[]
    for _ in range(n_cycles):
        a,b=rng.choice(derived,2,replace=False); graph.add_edge(a,b); graph.add_edge(b,a)
        rules[b].append((a,)); rules[a].append((b,)); cycles.append((a,b))
    return base,observed,rules,latent,graph,cycles

def conjunction(v):
    if "F" in v:return "F"
    if "C" in v:return "C"
    if all(x=="T" for x in v):return "T"
    return "U"
def disjunction(v):
    if "T" in v:return "T"
    if "C" in v:return "C"
    if all(x=="F" for x in v):return "F"
    return "U"

def run(seed,mode,max_iter=200):
    base,obs,rules,truth,g,cycles=make_case(seed)
    state={b:obs[b] for b in base}; derived=list(rules); state.update({d:"U" for d in derived})
    for _ in range(max_iter):
        changed=False; new=state.copy()
        for d in derived:
            vals=[]
            for rule in rules[d]:
                pv=[]
                for p in rule:
                    x=state[p]
                    if mode=="optimistic" and x=="U":x="T"
                    elif mode=="pessimistic" and x=="U":x="F"
                    pv.append(x)
                vals.append(conjunction(pv))
            new[d]=disjunction(vals) if vals else "U"
            changed |= new[d]!=state[d]
        state=new
        if not changed:break
    if mode not in ("optimistic","pessimistic","kleene","grounded"):raise ValueError(mode)
    resolved=[x for x in state if state[x] in ("T","F")]
    incorrect=sum((state[x]=="T")!=truth[x] for x in resolved)
    scc=list(nx.strongly_connected_components(g)); cyc=set()
    for c in scc:
        if len(c)>1:cyc.update(c)
        elif g.has_edge(next(iter(c)),next(iter(c))):cyc.update(c)
    return dict(seed=seed,mode=mode,accuracy=1-incorrect/len(resolved) if resolved else np.nan,
      coverage=len(resolved)/len(state),resolved=len(resolved),incorrect_resolved=incorrect,
      unknown=sum(x=="U" for x in state.values()),conflict=sum(x=="C" for x in state.values()),
      derived_unknown=sum(state[x]=="U" for x in derived),derived_conflict=sum(state[x]=="C" for x in derived),
      derived_resolved=sum(state[x] in ("T","F") for x in derived),cyclic_nodes=len(cyc),
      cyclic_unknown=sum(state[x]=="U" for x in cyc),cycle_pairs=len(cycles))

def main():
    p=argparse.ArgumentParser();p.add_argument("--replicates",type=int,default=100)
    p.add_argument("--output",default="omega_topology_15_results.csv");a=p.parse_args()
    rows=[run(s,m) for s in range(151000,151000+a.replicates) for m in ("optimistic","pessimistic","kleene","grounded")]
    d=pd.DataFrame(rows);d.to_csv(a.output,index=False)
    cols=["accuracy","coverage","incorrect_resolved","unknown","conflict","derived_unknown","derived_conflict","derived_resolved","cyclic_nodes","cyclic_unknown"]
    print(d.groupby("mode")[cols].mean().round(4).to_string())
    print(f"Runs: {len(d)}; paired seeds: {a.replicates}; base=30; derived=100; injected cycles=12")
if __name__=="__main__":main()
