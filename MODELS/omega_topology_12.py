#!/usr/bin/env python3
"""Ω-Topology-12: local provenance, trust weighting, and independent-source quorum.

Exploratory simulation. Requires Python 3, numpy, networkx, pandas.
"""
import argparse
from collections import defaultdict, Counter
import numpy as np
import pandas as pd
import networkx as nx

def run(seed, mode, ticks=160, n=28, noise_rate=0.30):
    rng=np.random.default_rng(seed)
    graph=nx.cycle_graph(n)
    candidates=list(nx.non_edges(graph)); rng.shuffle(candidates)
    graph.add_edges_from(candidates[:14])
    original={tuple(sorted(e)) for e in graph.edges}
    demands=[]
    while len(demands)<8:
        s,t=map(int,rng.choice(n,2,replace=False))
        if (s,t) not in demands and (t,s) not in demands: demands.append((s,t))
    training,heldout=demands[:6],demands[6:]
    reports=[defaultdict(Counter) for _ in range(n)]
    trust=[defaultdict(lambda:0.5) for _ in range(n)]
    train_series=[]; held_series=[]; connected=[]
    repairs=false_repairs=0
    for _ in range(ticks):
        edges=list(graph.edges)
        if edges: graph.remove_edge(*edges[int(rng.integers(len(edges)))])
        local_true=[set() for _ in range(n)]
        for source,target in training:
            try: path=nx.shortest_path(graph,source,target)
            except nx.NetworkXNoPath: continue
            for a,b in zip(path[:-1],path[1:]):
                edge=tuple(sorted((a,b)))
                for receiver in (a,b):
                    local_true[receiver].add(edge)
                    reports[receiver][edge][a]+=1
                    reports[receiver][edge][b]+=1
        missing=[tuple(sorted(e)) for e in nx.non_edges(graph)]
        for source in range(n):
            if rng.random()<noise_rate:
                edge=missing[int(rng.integers(len(missing)))]
                receiver=int(rng.integers(n))
                reports[receiver][edge][source]+=1
        for receiver in range(n):
            for edge in local_true[receiver]:
                for source in reports[receiver][edge]:
                    trust[receiver][source]=min(1.0,trust[receiver][source]+0.08)
        nominations={}
        for u in range(n):
            options=[]
            for edge,source_counts in reports[u].items():
                if u not in edge or graph.has_edge(*edge): continue
                if mode=="raw": score=sum(source_counts.values())
                elif mode=="trust": score=sum(c*trust[u][source] for source,c in source_counts.items())
                elif mode=="quorum": score=len(source_counts)
                else: raise ValueError(mode)
                neighbor=edge[1] if edge[0]==u else edge[0]
                options.append((neighbor,score))
            if options:
                best=max(score for _,score in options)
                ties=[neighbor for neighbor,score in options if score==best]
                nominations[u]=ties[int(rng.integers(len(ties)))]
        mutual=[(u,v) for u,v in nominations.items()
                if u<v and nominations.get(v)==u and not graph.has_edge(u,v)]
        if mode=="quorum":
            mutual=[(u,v) for u,v in mutual
                    if len(reports[u].get((u,v),{}))>=2
                    and len(reports[v].get((u,v),{}))>=2]
        chosen=mutual[int(rng.integers(len(mutual)))] if mutual else None
        if chosen:
            if chosen not in original: false_repairs+=1
            graph.add_edge(*chosen); repairs+=1
        def task_rate(pairs):
            values=[]
            for a,b in pairs:
                try: values.append(nx.shortest_path_length(graph,a,b)<=7)
                except nx.NetworkXNoPath: values.append(False)
            return float(np.mean(values))
        train_series.append(task_rate(training))
        held_series.append(task_rate(heldout))
        connected.append(nx.is_connected(graph))
    return dict(seed=seed,mode=mode,train=np.mean(train_series),
                heldout=np.mean(held_series),connected=np.mean(connected),
                components=nx.number_connected_components(graph),
                repairs=repairs,false_repairs=false_repairs,
                false_repair_rate=false_repairs/repairs if repairs else 0.0)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--replicates",type=int,default=40)
    parser.add_argument("--ticks",type=int,default=160)
    parser.add_argument("--output",default="omega_topology_12_results.csv")
    parser.add_argument("--noise-rate",type=float,default=0.30)
    args=parser.parse_args()
    rows=[]
    for seed in range(121000,121000+args.replicates):
        for mode in ("raw","trust","quorum"):
            rows.append(run(seed,mode,args.ticks,noise_rate=args.noise_rate))
    frame=pd.DataFrame(rows)
    frame.to_csv(args.output,index=False)
    cols=["train","heldout","connected","components","repairs","false_repairs","false_repair_rate"]
    print(frame.groupby("mode")[cols].mean().round(5).to_string())
    print(f"Runs: {len(frame)}; paired seeds: {args.replicates}; ticks/run: {args.ticks}; noise_rate={args.noise_rate}")
if __name__=="__main__": main()
