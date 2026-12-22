#!/usr/bin/env python3
"""Omega-Topology-07: functional integrity under edge failure and rewiring."""
import argparse
import numpy as np
import networkx as nx
import pandas as pd

def task_score(g, demands, max_hops=7):
    dmap={s:nx.single_source_shortest_path_length(g,s) for s,_ in demands}
    ok=0; eff=0.0
    for s,t in demands:
        d=dmap[s].get(t)
        if d is not None:
            eff += 1.0/d
            if d<=max_hops: ok+=1
    return ok/len(demands),eff/len(demands)

def local_edge(g,rng,agents=6,walk_len=8):
    scores={}; n=g.number_of_nodes()
    for _ in range(agents):
        cur=int(rng.integers(n)); trail=[cur]
        for __ in range(walk_len):
            nbr=list(g.neighbors(cur))
            if not nbr: break
            cur=int(rng.choice(nbr)); trail.append(cur)
        for i,u in enumerate(trail):
            for j in range(i+2,min(len(trail),i+5)):
                v=trail[j]
                if u!=v and not g.has_edge(u,v):
                    e=tuple(sorted((u,v))); scores[e]=scores.get(e,0)+1/(j-i-1)
    if not scores:
        c=list(nx.non_edges(g)); return c[int(rng.integers(len(c)))] if c else None
    m=max(scores.values()); tied=[e for e,x in scores.items() if abs(x-m)<1e-12]
    return tied[int(rng.integers(len(tied)))]

def function_edge(g,demands,rng,max_hops=7):
    ds={s:nx.single_source_shortest_path_length(g,s) for s,_ in demands}
    dt={t:nx.single_source_shortest_path_length(g,t) for _,t in demands}
    best=-1e30; ties=[]
    for u,v in nx.non_edges(g):
        ok=0; eff=0.0
        for s,t in demands:
            d=min(ds[s].get(t,10**6),
                  ds[s].get(u,10**6)+1+dt[t].get(v,10**6),
                  ds[s].get(v,10**6)+1+dt[t].get(u,10**6))
            if d<=max_hops: ok+=1
            if d<10**6: eff+=1/d
        score=100*ok/len(demands)+5*eff/len(demands)
        if score>best+1e-12: best=score; ties=[(u,v)]
        elif abs(score-best)<=1e-12: ties.append((u,v))
    return ties[int(rng.integers(len(ties)))] if ties else None

def simulate(seed,arm,ticks=180,n=24,demand_count=8):
    rng=np.random.default_rng(seed); g=nx.cycle_graph(n)
    candidates=list(nx.non_edges(g)); rng.shuffle(candidates); g.add_edges_from(candidates[:12])
    demands=[]
    for _ in range(demand_count):
        s,t=rng.choice(list(range(n)),size=2,replace=False); demands.append((int(s),int(t)))
    initial,_=task_score(g,demands)
    succ=[]; effs=[]; connected=[]; edge_counts=[]
    for _ in range(ticks):
        edges=list(g.edges)
        if edges: g.remove_edge(*edges[int(rng.integers(len(edges)))])
        if arm=="random":
            c=list(nx.non_edges(g))
            if c: g.add_edge(*c[int(rng.integers(len(c)))])
        elif arm=="local":
            e=local_edge(g,rng)
            if e: g.add_edge(*e)
        elif arm=="function":
            e=function_edge(g,demands,rng)
            if e: g.add_edge(*e)
        elif arm!="none": raise ValueError(arm)
        a,b=task_score(g,demands); succ.append(a); effs.append(b)
        connected.append(nx.is_connected(g)); edge_counts.append(g.number_of_edges())
    final,final_eff=task_score(g,demands); comps=nx.number_connected_components(g)
    return dict(seed=seed,arm=arm,initial_task_success=initial,
      mean_task_success=float(np.mean(succ)),final_task_success=final,
      mean_task_efficiency=float(np.mean(effs)),final_task_efficiency=final_eff,
      connected_fraction=float(np.mean(connected)),final_connected=nx.is_connected(g),
      mean_edges=float(np.mean(edge_counts)),final_edges=g.number_of_edges(),
      final_components=comps,final_cycle_rank=g.number_of_edges()-n+comps)

def main():
    p=argparse.ArgumentParser(); p.add_argument("--replicates",type=int,default=12)
    p.add_argument("--ticks",type=int,default=180); p.add_argument("--output",default="omega_topology_07_results.csv")
    a=p.parse_args(); rows=[]
    for seed in range(77000,77000+a.replicates):
        for arm in ("none","local","random","function"):
            rows.append(simulate(seed,arm,a.ticks))
    df=pd.DataFrame(rows); df.to_csv(a.output,index=False)
    print(df.groupby("arm").mean(numeric_only=True).drop(columns=["seed"]).round(4))
    print("Runs:",len(df),"paired seeds:",a.replicates,"ticks/run:",a.ticks)
if __name__=="__main__": main()
