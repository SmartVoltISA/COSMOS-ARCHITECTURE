#!/usr/bin/env python3
"""Ω-Topology-19: noisy dependency maps, false links, and evidence revision.

Synthetic DAG; compares RAW candidate map, TRUST thresholding, and REVISED
map after partial audits. FULL is the ground-truth impact oracle.
"""
import argparse
import numpy as np
import pandas as pd
import networkx as nx

N_BASE, N_DERIVED = 32, 120
DETECTION = (0.50, 0.75, 0.95)
FALSE_RATE = (0.05, 0.15, 0.30)
AUDIT_FRACTION = 0.25

def make_graph(seed):
    rng = np.random.default_rng(seed)
    g = nx.DiGraph()
    bases = [f"B{i}" for i in range(N_BASE)]
    g.add_nodes_from(bases)
    available = bases[:]
    for i in range(N_DERIVED):
        node = f"D{i}"
        width = int(rng.integers(1, 4))
        parents = list(rng.choice(available, size=min(width, len(available)), replace=False))
        g.add_edges_from((p, node) for p in parents)
        g.add_node(node)
        available.append(node)
    return g, bases

def make_candidate_map(g, seed, detection, false_rate):
    rng = np.random.default_rng(seed + 91001)
    true_edges = list(g.edges())
    candidates = {}
    for edge in true_edges:
        if rng.random() < detection:
            score = 1 + int(rng.random() < 0.75) + int(rng.random() < 0.25)
            candidates[edge] = {"truth": True, "score": score}
    order = {n:i for i,n in enumerate(nx.topological_sort(g))}
    possible = [(u,v) for u in g.nodes for v in g.nodes
                if order[u] < order[v] and u != v and not g.has_edge(u,v)]
    n_false = int(round(len(true_edges) * false_rate))
    if possible:
        chosen = rng.choice(len(possible), size=min(n_false, len(possible)), replace=False)
        for idx in chosen:
            edge = possible[int(idx)]
            score = 1 + int(rng.random() < 0.25) + int(rng.random() < 0.10)
            candidates[edge] = {"truth": False, "score": score}
    keys = list(candidates)
    n_audit = int(round(len(keys) * 0.25))
    audited = set(rng.choice(len(keys), size=min(n_audit,len(keys)), replace=False).tolist()) if keys else set()
    for i, edge in enumerate(keys):
        candidates[edge]["audited"] = i in audited
    return candidates

def affected_nodes(g, changed):
    out = set()
    for n in changed:
        out.update(nx.descendants(g,n))
    return out

def inferred_impact(nodes, edges, changed):
    h = nx.DiGraph()
    h.add_nodes_from(nodes)
    h.add_edges_from(edges)
    out = set()
    for n in changed:
        if n in h:
            out.update(nx.descendants(h,n))
    return out

def one_run(seed, detection, false_rate):
    g,bases = make_graph(seed)
    rng = np.random.default_rng(seed + 190019)
    changed = list(rng.choice(bases, size=3, replace=False))
    truth = affected_nodes(g, changed)
    cand = make_candidate_map(g,seed,detection,false_rate)
    raw_edges = list(cand)
    trust_edges = [e for e,d in cand.items() if d["score"] >= 2]
    # Keep un-audited candidates provisional; remove only audited false links.
    revised_edges = [e for e,d in cand.items()
                     if not (d["audited"] and not d["truth"])]
    methods = {"RAW":raw_edges,"TRUST":trust_edges,"REVISED":revised_edges}
    rows=[]
    for method,edges in methods.items():
        estimate = inferred_impact(g.nodes,edges,changed)
        tp=len(estimate & truth)
        fp=len(estimate-truth)
        fn=len(truth-estimate)
        rows.append({
            "seed":seed,"detection":detection,"false_rate":false_rate,"method":method,
            "true_edges":g.number_of_edges(),"candidate_edges":len(cand),
            "audited_edges":sum(d["audited"] for d in cand.values()),
            "true_impact":len(truth),"estimated_impact":len(estimate),
            "true_positive":tp,"false_positive":fp,"false_negative":fn,
            "impact_recall":tp/len(truth) if truth else 1.0,
            "impact_precision":tp/len(estimate) if estimate else (1.0 if not truth else 0.0),
            "edge_recall":sum(1 for e,d in cand.items() if d["truth"] and e in edges)/g.number_of_edges(),
            "edge_false_included":sum(1 for e,d in cand.items() if not d["truth"] and e in edges),
        })
    rows.append({
        "seed":seed,"detection":detection,"false_rate":false_rate,"method":"FULL",
        "true_edges":g.number_of_edges(),"candidate_edges":len(cand),
        "audited_edges":sum(d["audited"] for d in cand.values()),
        "true_impact":len(truth),"estimated_impact":len(truth),
        "true_positive":len(truth),"false_positive":0,"false_negative":0,
        "impact_recall":1.0,"impact_precision":1.0,"edge_recall":1.0,
        "edge_false_included":0,
    })
    return rows

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--replicates",type=int,default=40)
    p.add_argument("--output",default="omega_topology_19_results.csv")
    a=p.parse_args()
    rows=[]
    for seed in range(190000,190000+a.replicates):
        for detection in DETECTION:
            for false_rate in FALSE_RATE:
                rows.extend(one_run(seed,detection,false_rate))
    df=pd.DataFrame(rows)
    df.to_csv(a.output,index=False)
    cols=["impact_recall","impact_precision","true_impact","estimated_impact",
          "false_positive","false_negative","edge_recall","edge_false_included"]
    print(df.groupby(["detection","false_rate","method"])[cols].mean().round(4).to_string())
    print(f"Runs: {len(df)} rows; seeds={a.replicates}; conditions={len(DETECTION)*len(FALSE_RATE)}")
if __name__=="__main__":
    main()
