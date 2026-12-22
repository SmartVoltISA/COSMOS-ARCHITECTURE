#!/usr/bin/env python3
"""Ω-Topology-11: delayed/lossy gossip for distributed structural repair.

Messages travel only across currently active graph edges. A message carries
evidence for a previously observed endpoint pair; it has random delay and
may be dropped. Local agents do not receive the global topology.
Requires Python 3, numpy, networkx, pandas.
"""
import argparse
from collections import Counter
import numpy as np
import networkx as nx
import pandas as pd

def success(g, pairs, cutoff=7):
    out=[]
    for s,t in pairs:
        try: out.append(nx.shortest_path_length(g,s,t) <= cutoff)
        except nx.NetworkXNoPath: out.append(False)
    return float(np.mean(out))

def run(seed, mode, ticks=160, n=28, delay_max=3, delivery=0.75):
    rng=np.random.default_rng(seed)
    g=nx.cycle_graph(n)
    non=list(nx.non_edges(g)); rng.shuffle(non); g.add_edges_from(non[:14])
    demands=[]
    while len(demands)<8:
        s,t=map(int,rng.choice(n,2,replace=False))
        if (s,t) not in demands and (t,s) not in demands: demands.append((s,t))
    train,held=demands[:6],demands[6:]
    knowledge=[Counter() for _ in range(n)]
    global_mem=Counter()
    inbox=[]
    train_s=[]; held_s=[]; conn=[]; edge_n=[]
    sent=delivered=dropped=repairs=0
    for tick in range(ticks):
        es=list(g.edges)
        if es: g.remove_edge(*es[int(rng.integers(len(es)))])
        for s,t in train:
            try: path=nx.shortest_path(g,s,t)
            except nx.NetworkXNoPath: continue
            for u,v in zip(path[:-1],path[1:]):
                e=tuple(sorted((u,v)))
                knowledge[u][e]+=1; knowledge[v][e]+=1; global_mem[e]+=1
        remaining=[]
        for due,recipient,evidence_edge,value in inbox:
            if due<=tick:
                knowledge[recipient][evidence_edge]=max(knowledge[recipient][evidence_edge],value)
                delivered+=1
            else: remaining.append((due,recipient,evidence_edge,value))
        inbox=remaining
        if mode=="gossip":
            for u,v in list(g.edges):
                for sender,receiver in ((u,v),(v,u)):
                    items=sorted(knowledge[sender].items(),key=lambda z:(-z[1],z[0]))[:3]
                    for e,val in items:
                        sent+=1
                        if rng.random()<=delivery:
                            due=tick+int(rng.integers(1,delay_max+1))
                            inbox.append((due,receiver,e,val))
                        else: dropped+=1
        chosen=None
        if mode=="central":
            missing={tuple(sorted(e)) for e in nx.non_edges(g)}
            opts=[(e,c) for e,c in global_mem.items() if e in missing]
            if opts:
                best=max(c for e,c in opts); ties=[e for e,c in opts if c==best]
                chosen=ties[int(rng.integers(len(ties)))]
        elif mode in ("local","gossip"):
            nominations={}
            for u in range(n):
                opts=[(e[1] if e[0]==u else e[0],val)
                      for e,val in knowledge[u].items()
                      if u in e and not g.has_edge(*e)]
                if opts:
                    best=max(val for v,val in opts)
                    ties=[v for v,val in opts if val==best]
                    nominations[u]=ties[int(rng.integers(len(ties)))]
            mutual=[(u,v) for u,v in nominations.items()
                    if u<v and nominations.get(v)==u and not g.has_edge(u,v)]
            if mutual: chosen=mutual[int(rng.integers(len(mutual)))]
        elif mode=="random":
            missing=list(nx.non_edges(g))
            if missing: chosen=tuple(missing[int(rng.integers(len(missing)))])
        elif mode!="none": raise ValueError(mode)
        if chosen is not None: g.add_edge(*chosen); repairs+=1
        train_s.append(success(g,train)); held_s.append(success(g,held))
        conn.append(nx.is_connected(g)); edge_n.append(g.number_of_edges())
    return dict(seed=seed,mode=mode,mean_train=np.mean(train_s),
                mean_holdout=np.mean(held_s),connected_fraction=np.mean(conn),
                final_components=nx.number_connected_components(g),
                mean_edges=np.mean(edge_n),repairs=repairs,
                messages_sent=sent,messages_delivered=delivered,messages_dropped=dropped)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--replicates",type=int,default=30); p.add_argument("--ticks",type=int,default=160)
    p.add_argument("--output",default="omega_topology_11_results.csv")
    p.add_argument("--delay-max",type=int,default=3); p.add_argument("--delivery",type=float,default=.75)
    a=p.parse_args(); rows=[]
    for seed in range(111000,111000+a.replicates):
        for mode in ("none","random","central","local","gossip"):
            rows.append(run(seed,mode,a.ticks,delay_max=a.delay_max,delivery=a.delivery))
    df=pd.DataFrame(rows); df.to_csv(a.output,index=False)
    cols=["mean_train","mean_holdout","connected_fraction","final_components","mean_edges","repairs","messages_sent","messages_delivered","messages_dropped"]
    print(df.groupby("mode")[cols].mean().round(4).to_string())
    print(f"Runs: {len(df)}; paired seeds: {a.replicates}; ticks/run: {a.ticks}; delay=1..{a.delay_max}; delivery={a.delivery}")
if __name__=="__main__": main()
