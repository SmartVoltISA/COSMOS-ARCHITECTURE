#!/usr/bin/env python3
"""Ω-Topology-20: cyclic dependencies, noisy audits, and delayed confirmation.
Exploratory synthetic model. Requires numpy, pandas, networkx.
"""
import argparse
import numpy as np
import pandas as pd
import networkx as nx

def build_case(seed, n_base=24, n_derived=80):
    rng=np.random.default_rng(seed)
    bases=[f"B{i}" for i in range(n_base)]
    base_truth={b: bool(rng.integers(0,2)) for b in bases}
    rules={}
    nodes=bases[:]
    for i in range(n_derived):
        d=f"D{i}"; alts=[]
        for _ in range(int(rng.integers(1,3))):
            width=int(rng.integers(1,3))
            parents=list(rng.choice(nodes,size=min(width,len(nodes)),replace=False))
            alts.append(tuple(parents))
        rules[d]=alts; nodes.append(d)
    derived=list(rules)
    for _ in range(8):
        a,b=rng.choice(derived,size=2,replace=False)
        ra=int(rng.integers(0,len(rules[a]))); rb=int(rng.integers(0,len(rules[b])))
        rules[a][ra]=tuple(dict.fromkeys(rules[a][ra]+(b,)))
        rules[b][rb]=tuple(dict.fromkeys(rules[b][rb]+(a,)))
    return bases,base_truth,rules

def fixed_point(bases,base_values,rules,max_iter=1000):
    vals={b:bool(base_values[b]) for b in bases}
    for d in rules: vals[d]=False
    for it in range(max_iter):
        changed=False; nxt=dict(vals)
        for d,alts in rules.items():
            v=any(all(vals.get(p,False) for p in alt) for alt in alts)
            if v!=vals[d]: nxt[d]=v; changed=True
        vals=nxt
        if not changed:return vals,it+1
    raise RuntimeError("fixed point did not converge")

def make_graph(bases,rules):
    g=nx.DiGraph(); g.add_nodes_from(bases)
    for d,alts in rules.items():
        g.add_node(d)
        for alt in alts:
            for p in alt:g.add_edge(p,d)
    return g

def run_one(seed,hidden_rate,false_rate,audit_delay,method):
    rng=np.random.default_rng(seed+int(hidden_rate*10000)+int(false_rate*1000)+audit_delay*13)
    bases,base_truth,rules=build_case(seed); graph=make_graph(bases,rules)
    changed=list(rng.choice(bases,size=3,replace=False))
    new_base=dict(base_truth)
    for b in changed:new_base[b]=not new_base[b]
    before=fixed_point(bases,base_truth,rules)[0]
    oracle=fixed_point(bases,new_base,rules)[0]
    truly_affected={d for d in rules if before[d]!=oracle[d]}
    true_edges=list(graph.edges()); true_edge_set=set(true_edges); observed=set()
    for e in true_edges:
        if rng.random()>=hidden_rate:observed.add(e)
    all_nodes=bases+list(rules)
    candidates=[(u,v) for u in all_nodes for v in rules if u!=v and (u,v) not in true_edge_set]
    nfalse=int(len(true_edges)*false_rate/(1-false_rate)) if false_rate<1 else len(true_edges)
    if candidates and nfalse:
        for idx in rng.choice(len(candidates),size=min(nfalse,len(candidates)),replace=False):
            observed.add(candidates[int(idx)])
    audit_records=[]
    for e in sorted(observed):
        positive=e in true_edge_set
        if rng.random()<0.08:positive=not positive
        audit_records.append((e,positive))
    available=[(e,p) for e,p in audit_records if rng.random()>=min(.9,audit_delay/10)]
    if method=="fixed":inferred=set(observed)
    elif method=="trust":inferred={e for e,p in available if p}
    elif method=="scc":
        pos={e for e,p in available if p}; known={e for e,p in available}
        unknown={e for e in observed if e not in known}
        temp=nx.DiGraph();temp.add_nodes_from(all_nodes);temp.add_edges_from(observed)
        provisional=set()
        for comp in nx.strongly_connected_components(temp):
            if len(comp)>1:provisional.update(e for e in unknown if e[0] in comp and e[1] in comp)
        inferred=pos|provisional
    else:raise ValueError(method)
    ig=nx.DiGraph();ig.add_nodes_from(all_nodes);ig.add_edges_from(inferred)
    affected=set()
    for b in changed:affected.update(nx.descendants(ig,b))
    affected &= set(rules)
    result=dict(before)
    for b in changed:result[b]=new_base[b]
    for _ in range(300):
        changed_flag=False;nxt=dict(result)
        for d in rules:
            if d in affected:
                alts=[]
                for alt in rules[d]:
                    kept=tuple(p for p in alt if (p,d) in inferred)
                    if len(kept)==len(alt):alts.append(kept)
                v=any(all(result.get(p,False) for p in alt) for alt in alts)
                if v!=result[d]:nxt[d]=v;changed_flag=True
        result=nxt
        if not changed_flag:break
    tp=len(affected&truly_affected);fp=len(affected-truly_affected);fn=len(truly_affected-affected)
    precision=tp/(tp+fp) if tp+fp else 1.0
    recall=tp/(tp+fn) if tp+fn else 1.0
    mismatches=sum(result[d]!=oracle[d] for d in rules)
    cg=nx.DiGraph();cg.add_nodes_from(all_nodes);cg.add_edges_from(inferred)
    sccs=[c for c in nx.strongly_connected_components(cg) if len(c)>1]
    return dict(seed=seed,hidden_rate=hidden_rate,false_rate=false_rate,audit_delay=audit_delay,
      method=method,precision=precision,recall=recall,affected_true=len(truly_affected),
      predicted_affected=len(affected),false_positive=fp,false_negative=fn,
      state_mismatches=mismatches,inferred_edges=len(inferred),scc_count=len(sccs))

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--replicates",type=int,default=40)
    p.add_argument("--output",default="omega_topology_20_results.csv")
    a=p.parse_args();rows=[]
    conditions=[(.10,.05,1),(.25,.15,3),(.40,.30,6)]
    for seed in range(20000,20000+a.replicates):
        for h,f,d in conditions:
            for m in ("fixed","trust","scc"):rows.append(run_one(seed,h,f,d,m))
    df=pd.DataFrame(rows);df.to_csv(a.output,index=False)
    print(df.groupby(["hidden_rate","false_rate","audit_delay","method"])[
      ["precision","recall","state_mismatches","predicted_affected","affected_true",
       "inferred_edges","scc_count"]].mean().round(4).to_string())
    print(f"Runs: {len(df)}")

if __name__=="__main__":main()
