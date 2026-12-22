#!/usr/bin/env python3
"""Ω-Topology-13: coordinated false reports, provenance similarity, and revision."""
import argparse
from collections import defaultdict, Counter
import numpy as np
import pandas as pd

def run(seed, ticks=120, n_sources=20, n_receivers=24, n_true=10, n_false=10, noise_delivery=0.78):
    rng=np.random.default_rng(seed)
    candidates=[f"E{i:02d}" for i in range(n_true+n_false)]
    truth={e:(i<n_true) for i,e in enumerate(candidates)}
    colluders=set(range(6))
    source_claims={s:(set(candidates[n_true:]) if s in colluders else set(e for e in candidates[:n_true] if rng.random()<0.65)) for s in range(n_sources)}
    reports=[defaultdict(Counter) for _ in range(n_receivers)]
    reliability=[defaultdict(lambda:0.5) for _ in range(n_receivers)]
    methods=("raw","quorum","diversity","revisable")
    accepted={m:[set() for _ in range(n_receivers)] for m in methods}
    revoked={m:0 for m in methods}; pre_audit={m:0 for m in methods}
    audited_false=set(candidates[n_true:n_true+4])
    for tick in range(ticks):
        for source in range(n_sources):
            if rng.random()<noise_delivery:
                receiver=int(rng.integers(n_receivers))
                for edge in source_claims[source]:
                    if rng.random()<0.92: reports[receiver][edge][source]+=1
        if tick==80:
            for receiver in range(n_receivers):
                for edge in audited_false:
                    reports[receiver][edge].clear()
                    for method in methods:
                        if edge in accepted[method][receiver]:
                            accepted[method][receiver].remove(edge); revoked[method]+=1
                    for source in range(n_sources):
                        if edge in source_claims[source]:
                            reliability[receiver][source]=max(0.05,reliability[receiver][source]-0.30)
        for receiver in range(n_receivers):
            observed_profile={source:set(edge for edge,counts in reports[receiver].items() if counts.get(source,0)>0) for source in range(n_sources)}
            for edge in candidates:
                source_counts=reports[receiver][edge]
                if not source_counts: continue
                raw_score=sum(source_counts.values()); quorum_score=len(source_counts)
                clusters=[]
                for source in sorted(source_counts):
                    profile=observed_profile[source]
                    for cluster in clusters:
                        other=observed_profile[cluster[0]]; union=profile|other
                        similarity=len(profile&other)/len(union) if union else 1.0
                        if similarity>=0.75: cluster.append(source); break
                    else: clusters.append([source])
                diversity_score=len(clusters)
                weighted_score=sum(reliability[receiver][source] for source in source_counts)
                scores={"raw":raw_score,"quorum":quorum_score,"diversity":diversity_score,"revisable":weighted_score}
                thresholds={"raw":8,"quorum":3,"diversity":2,"revisable":1.6}
                for method in methods:
                    if scores[method]>=thresholds[method] and edge not in accepted[method][receiver]:
                        accepted[method][receiver].add(edge)
        if tick==79:
            for method in methods:
                pre_audit[method]=sum(1 for receiver in range(n_receivers) for edge in accepted[method][receiver] if not truth[edge])
    out={"seed":seed}
    for method in methods:
        false_edges=[(r,e) for r in range(n_receivers) for e in accepted[method][r] if not truth[e]]
        true_edges=[(r,e) for r in range(n_receivers) for e in accepted[method][r] if truth[e]]
        audited_remaining=sum(1 for r in range(n_receivers) for e in accepted[method][r] if e in audited_false)
        out[f"{method}_false_pre_audit"]=pre_audit[method]
        out[f"{method}_false_end"]=len(false_edges); out[f"{method}_true_end"]=len(true_edges)
        out[f"{method}_audited_false_end"]=audited_remaining; out[f"{method}_revocations"]=revoked[method]
    return out

def main():
    p=argparse.ArgumentParser(); p.add_argument("--replicates",type=int,default=60)
    p.add_argument("--ticks",type=int,default=120); p.add_argument("--output",default="omega_topology_13_results.csv")
    a=p.parse_args()
    rows=[run(seed,ticks=a.ticks) for seed in range(131000,131000+a.replicates)]
    frame=pd.DataFrame(rows); frame.to_csv(a.output,index=False)
    cols=[c for c in frame.columns if c!="seed"]
    print(frame[cols].mean().round(3).to_string())
    print(f"Runs: {len(frame)} seeds; receivers=24; sources=20; ticks={a.ticks}")
if __name__=="__main__": main()
