#!/usr/bin/env python3
"""Ω-Topology-21: uncertainty and contradiction in cyclic dependency graphs.
Requires Python 3, numpy, pandas, networkx.
Uses monotone fixed-point semantics for Kleene three-valued and Belnap four-valued logic.
"""
import argparse
import numpy as np
import pandas as pd
import networkx as nx

U=(False,False); T=(True,False); F=(False,True); C=(True,True)

def make_case(seed,n_base=30,n_derived=100,n_cycles=10):
    rng=np.random.default_rng(seed)
    bases=[f"B{i}" for i in range(n_base)]
    truth={b:bool(rng.integers(0,2)) for b in bases}
    rules={}; available=bases[:]
    for i in range(n_derived):
        d=f"D{i}"; alts=[]
        for _ in range(int(rng.integers(1,3))):
            width=int(rng.integers(1,4))
            parents=list(rng.choice(available,size=min(width,len(available)),replace=False))
            alts.append(tuple(parents))
        rules[d]=alts; available.append(d)
    derived=list(rules)
    for _ in range(n_cycles):
        a,b=rng.choice(derived,size=2,replace=False)
        ia=int(rng.integers(len(rules[a]))); ib=int(rng.integers(len(rules[b])))
        rules[a][ia]=tuple(dict.fromkeys(rules[a][ia]+(b,)))
        rules[b][ib]=tuple(dict.fromkeys(rules[b][ib]+(a,)))
    return bases,truth,rules

def boolean_fp(bases,basevals,rules,max_iter=1000):
    vals={b:bool(basevals[b]) for b in bases}
    vals.update({d:False for d in rules})
    for it in range(max_iter):
        nxt=dict(vals)
        for d,alts in rules.items():
            nxt[d]=any(all(vals.get(p,False) for p in alt) for alt in alts)
        if nxt==vals:return vals,it+1
        vals=nxt
    raise RuntimeError("Boolean fixed point did not converge")

def b_and(a,b): return (a[0] and b[0],a[1] or b[1])
def b_or(a,b): return (a[0] or b[0],a[1] and b[1])
def belnap_fp(bases,baseev,rules,max_iter=1000):
    vals={b:baseev[b] for b in bases}; vals.update({d:U for d in rules})
    for it in range(max_iter):
        nxt=dict(vals)
        for d,alts in rules.items():
            value=F
            for alt in alts:
                term=T
                for parent in alt: term=b_and(term,vals[parent])
                value=b_or(value,term)
            nxt[d]=value
        if nxt==vals:return vals,it+1
        vals=nxt
    raise RuntimeError("Belnap fixed point did not converge")

def k_and(a,b):
    if a=="F" or b=="F":return "F"
    if a=="T" and b=="T":return "T"
    return "U"
def k_or(a,b):
    if a=="T" or b=="T":return "T"
    if a=="F" and b=="F":return "F"
    return "U"
def kleene_fp(bases,baseev,rules,max_iter=1000):
    vals={b:baseev[b] for b in bases}; vals.update({d:"U" for d in rules})
    for it in range(max_iter):
        nxt=dict(vals)
        for d,alts in rules.items():
            value="F"
            for alt in alts:
                term="T"
                for parent in alt:term=k_and(term,vals[parent])
                value=k_or(value,term)
            nxt[d]=value
        if nxt==vals:return vals,it+1
        vals=nxt
    raise RuntimeError("Kleene fixed point did not converge")

def observe(seed,bases,truth,missing,flip,conflict):
    rng=np.random.default_rng(seed+911)
    e4={}; e3={}; eb={}
    for b in bases:
        pos=neg=0
        for _ in range(int(rng.integers(2,5))):
            if rng.random()<missing:continue
            report=truth[b]
            if rng.random()<flip:report=not report
            if report:pos+=1
            else:neg+=1
        if rng.random()<conflict:
            if pos and not neg:neg+=1
            elif neg and not pos:pos+=1
            elif not pos and not neg:pos+=1;neg+=1
        e4[b]=(pos>0,neg>0)
        e3[b]="U" if pos and neg or (not pos and not neg) else ("T" if pos else "F")
        eb[b]=bool(pos>0)  # Deliberately lossy positive-wins Boolean baseline.
    return e4,e3,eb

def belnap_scc_fp(bases,baseev,rules):
    graph=nx.DiGraph(); graph.add_nodes_from(bases+list(rules))
    for d,alts in rules.items():
        for alt in alts:
            for parent in alt:graph.add_edge(parent,d)
    sccs=list(nx.strongly_connected_components(graph))
    condensed=nx.condensation(graph,sccs)
    order=list(nx.topological_sort(condensed))
    vals={b:baseev[b] for b in bases}; vals.update({d:U for d in rules})
    total_iterations=0
    for ci in order:
        members=set(condensed.nodes[ci]["members"])
        component=members.intersection(rules)
        if not component:continue
        for _ in range(1000):
            changed=False; nxt=dict(vals)
            for d in component:
                value=F
                for alt in rules[d]:
                    term=T
                    for parent in alt:term=b_and(term,vals[parent])
                    value=b_or(value,term)
                if value!=vals[d]:nxt[d]=value;changed=True
            vals=nxt; total_iterations+=1
            if not changed:break
        else:raise RuntimeError("SCC fixed point did not converge")
    return vals,total_iterations,len([c for c in sccs if len(c)>1])

def state4(x):
    return "C" if x==C else "T" if x==T else "F" if x==F else "U"

def run_case(seed,condition,method):
    missing,flip,conflict=condition
    bases,truth,rules=make_case(seed)
    oracle=boolean_fp(bases,truth,rules)[0]
    e4,e3,eb=observe(seed,bases,truth,missing,flip,conflict)
    if method=="BOOLEAN":
        pred=boolean_fp(bases,eb,rules)[0]
        states={d:("T" if pred[d] else "F") for d in rules}
        iterations=0; scc_count=0
    elif method=="KLEENE3":
        pred,iterations=kleene_fp(bases,e3,rules)
        states={d:pred[d] for d in rules}; scc_count=0
    elif method=="BELNAP4":
        pred,iterations=belnap_fp(bases,e4,rules)
        states={d:state4(pred[d]) for d in rules}; scc_count=0
    elif method=="BELNAP4_SCC":
        pred,iterations,scc_count=belnap_scc_fp(bases,e4,rules)
        states={d:state4(pred[d]) for d in rules}
    else:raise ValueError(method)
    resolved=[d for d in rules if states[d] in ("T","F")]
    correct=sum((states[d]=="T")==oracle[d] for d in resolved)
    return dict(seed=seed,condition=f"missing={missing};flip={flip};conflict={conflict}",
        method=method,accuracy=correct/len(resolved) if resolved else np.nan,
        coverage=len(resolved)/len(rules),
        conflict_rate=sum(states[d]=="C" for d in rules)/len(rules),
        unknown_rate=sum(states[d]=="U" for d in rules)/len(rules),
        false_resolved=sum((states[d]=="T")!=oracle[d] for d in resolved),
        derived_count=len(rules),fixed_point_iterations=iterations,scc_count=scc_count)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--replicates",type=int,default=100)
    parser.add_argument("--output",default="omega_topology_21_results.csv")
    args=parser.parse_args()
    conditions=[(.05,.05,.05),(.20,.15,.20),(.40,.25,.40)]
    methods=["BOOLEAN","KLEENE3","BELNAP4","BELNAP4_SCC"]
    rows=[run_case(seed,condition,method)
          for seed in range(21000,21000+args.replicates)
          for condition in conditions for method in methods]
    frame=pd.DataFrame(rows); frame.to_csv(args.output,index=False)
    metrics=["accuracy","coverage","conflict_rate","unknown_rate","false_resolved",
             "fixed_point_iterations","scc_count"]
    print(frame.groupby(["condition","method"])[metrics].mean().round(4).to_string())
    print(f"Runs: {len(frame)}; seeds: {args.replicates}")
if __name__=="__main__":main()
