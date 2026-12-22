#!/usr/bin/env python3
"""Ω-Topology-18: impact-boundary detection with incomplete dependencies.

A complete DAG is the simulator's ground truth. The system receives only a
sampled subset of dependency edges, then optionally discovers hidden edges.
Compare visible-only closure, uncertainty-aware expanded closure, and a
fixed-radius negative control against the full ground-truth impact boundary.
"""
import argparse
import numpy as np
import pandas as pd
import networkx as nx

def make_case(seed, n_base=40, n_derived=180):
    rng=np.random.default_rng(seed); g=nx.DiGraph()
    bases=[f'B{i}' for i in range(n_base)]; g.add_nodes_from(bases)
    available=bases[:]
    for i in range(n_derived):
        node=f'D{i}'
        for _ in range(int(rng.integers(1,4))):
            width=int(rng.integers(1,3))
            parents=list(rng.choice(available,size=min(width,len(available)),replace=False))
            for parent in parents: g.add_edge(parent,node)
        g.add_node(node); available.append(node)
    return g,bases

def choose_changes(seed,scenario,bases,truth_graph):
    rng=np.random.default_rng(seed+918)
    if scenario=='local': changed=[str(rng.choice(bases))]
    elif scenario=='cluster':
        desc={b:nx.descendants(truth_graph,b) for b in bases}; pairs=[]
        for i,a in enumerate(bases):
            for b in bases[i+1:]: pairs.append((len(desc[a]&desc[b]),a,b))
        pairs.sort(reverse=True); changed=[pairs[0][1],pairs[0][2]]
        extra=next((b for b in bases if b not in changed and len(desc[b]&(desc[changed[0]]|desc[changed[1]]))>=3),None)
        if extra: changed.append(extra)
    else: changed=list(rng.choice(bases,size=10,replace=False))
    return changed

def closure(adj,changed):
    out=set(); stack=list(changed)
    while stack:
        node=stack.pop()
        for child in adj.get(node,()):
            if child not in out: out.add(child); stack.append(child)
    return out

def radius2(adj,changed):
    first=set()
    for node in changed: first.update(adj.get(node,()))
    second=set()
    for child in first: second.update(adj.get(child,()))
    return first|second

def run(seed,scenario,missing,discovery):
    truth,bases=make_case(seed); changed=choose_changes(seed,scenario,bases,truth)
    truth_adj={n:list(truth.successors(n)) for n in truth.nodes}
    actual=closure(truth_adj,changed)
    rng=np.random.default_rng(seed+int(missing*10000)+int(discovery*100000)+333)
    visible={n:[] for n in truth.nodes}; hidden=[]
    for u,v in truth.edges:
        if rng.random()<1-missing: visible[u].append(v)
        else: hidden.append((u,v))
    expanded={n:list(vs) for n,vs in visible.items()}
    for u,v in hidden:
        if rng.random()<discovery: expanded[u].append(v)
    methods={'VISIBLE':closure(visible,changed),'EXPANDED':closure(expanded,changed),
             'RADIUS2':radius2(visible,changed),'ORACLE':actual}
    rows=[]
    for method,pred in methods.items():
        missed=len(actual-pred); extra=len(pred-actual)
        rows.append({'seed':seed,'scenario':scenario,'missing_fraction':missing,
          'discovery_probability':discovery,'method':method,'actual_affected':len(actual),
          'predicted_affected':len(pred),'missed_affected':missed,'extra_recomputed':extra,
          'recomputed_total':len(pred),'recall':len(actual&pred)/len(actual) if actual else 1.0})
    return rows

def main():
    p=argparse.ArgumentParser(); p.add_argument('--replicates',type=int,default=20)
    p.add_argument('--output',default='omega_topology_18_results.csv'); a=p.parse_args()
    rows=[]
    for seed in range(181000,181000+a.replicates):
      for scenario in ('local','cluster','global'):
       for missing in (0.10,0.25,0.40):
        for discovery in (0.0,0.25,0.50,1.0):
         rows.extend(run(seed,scenario,missing,discovery))
    df=pd.DataFrame(rows); df.to_csv(a.output,index=False)
    cols=['actual_affected','predicted_affected','missed_affected','extra_recomputed','recall']
    print(df.groupby(['scenario','missing_fraction','discovery_probability','method'])[cols].mean().round(4).to_string())
    print(f'Runs: {len(df)}; seeds={a.replicates}; cases={a.replicates*3*3*4}; rows include 4 methods')
if __name__=='__main__': main()
