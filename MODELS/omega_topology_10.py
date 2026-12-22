#!/usr/bin/env python3
"""Omega-Topology-10: distributed local memory vs centralized memory.

Requires Python 3, numpy, networkx, pandas.
A node records only successful transitions it locally traverses. Distributed
repair requires mutual endpoint nomination from local memories.
"""
import argparse
from collections import Counter
import numpy as np
import networkx as nx
import pandas as pd

def task_success(graph, pairs, cutoff=7):
    values=[]
    for source,target in pairs:
        try:
            values.append(nx.shortest_path_length(graph,source,target)<=cutoff)
        except nx.NetworkXNoPath:
            values.append(False)
    return float(np.mean(values))

def run(seed, mode, ticks=160, n=28):
    rng=np.random.default_rng(seed)
    graph=nx.cycle_graph(n)
    candidates=list(nx.non_edges(graph))
    rng.shuffle(candidates)
    graph.add_edges_from(candidates[:14])
    demands=[]
    while len(demands)<8:
        s,t=map(int,rng.choice(n,2,replace=False))
        if (s,t) not in demands and (t,s) not in demands:
            demands.append((s,t))
    training,heldout=demands[:6],demands[6:]
    central_memory=Counter()
    local_memory=[Counter() for _ in range(n)]
    train_series=[]; held_series=[]; connected=[]; edge_counts=[]
    repairs=0
    for _ in range(ticks):
        edges=list(graph.edges)
        if edges:
            graph.remove_edge(*edges[int(rng.integers(len(edges)))])
        # Each training episode follows a currently available shortest path.
        # Every traversed endpoint updates its own local memory.
        observed=Counter()
        for source,target in training:
            try:
                path=nx.shortest_path(graph,source,target)
                for u,v in zip(path[:-1],path[1:]):
                    edge=tuple(sorted((u,v)))
                    observed[edge]+=1
                    local_memory[u][v]+=1
                    local_memory[v][u]+=1
                    central_memory[edge]+=1
            except nx.NetworkXNoPath:
                pass
        missing_set={tuple(sorted(e)) for e in nx.non_edges(graph)}
        chosen=None
        if mode=="central":
            options=[(edge,count) for edge,count in central_memory.items()
                     if edge in missing_set]
            if options:
                best=max(count for edge,count in options)
                tied=[edge for edge,count in options if count==best]
                chosen=tied[int(rng.integers(len(tied)))]
        elif mode=="distributed":
            # Each vertex independently nominates its strongest remembered
            # missing neighbor. A repair is accepted only by mutual consent.
            nominations={}
            for u in range(n):
                options=[(v,count) for v,count in local_memory[u].items()
                         if not graph.has_edge(u,v)]
                if options:
                    best=max(count for v,count in options)
                    tied=[v for v,count in options if count==best]
                    nominations[u]=tied[int(rng.integers(len(tied)))]
            mutual=[(u,v) for u,v in nominations.items()
                    if u<v and nominations.get(v)==u and not graph.has_edge(u,v)]
            if mutual:
                chosen=mutual[int(rng.integers(len(mutual)))]
        elif mode=="random":
            missing=list(nx.non_edges(graph))
            if missing:
                chosen=tuple(missing[int(rng.integers(len(missing)))])
        elif mode!="none":
            raise ValueError(mode)
        if chosen is not None:
            graph.add_edge(*chosen)
            repairs+=1
        train_series.append(task_success(graph,training))
        held_series.append(task_success(graph,heldout))
        connected.append(nx.is_connected(graph))
        edge_counts.append(graph.number_of_edges())
    return {
        "seed":seed,"mode":mode,
        "mean_train":float(np.mean(train_series)),
        "mean_holdout":float(np.mean(held_series)),
        "connected_fraction":float(np.mean(connected)),
        "final_components":nx.number_connected_components(graph),
        "mean_edges":float(np.mean(edge_counts)),
        "repairs":repairs,
    }

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--replicates",type=int,default=30)
    parser.add_argument("--ticks",type=int,default=160)
    parser.add_argument("--output",default="omega_topology_10_results.csv")
    args=parser.parse_args()
    rows=[]
    for seed in range(101000,101000+args.replicates):
        for mode in ("none","random","central","distributed"):
            rows.append(run(seed,mode,args.ticks))
    frame=pd.DataFrame(rows)
    frame.to_csv(args.output,index=False)
    columns=["mean_train","mean_holdout","connected_fraction",
             "final_components","mean_edges","repairs"]
    print(frame.groupby("mode")[columns].mean().round(4).to_string())
    print(f"Runs: {len(frame)}; paired seeds: {args.replicates}; ticks/run: {args.ticks}")
if __name__=="__main__":
    main()
