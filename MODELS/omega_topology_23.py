#!/usr/bin/env python3
"""Ω-Topology-23: source independence, copied reports, changing reliability, aging, and authoritative correction."""
import argparse
import numpy as np
import pandas as pd

def simulate(seed, copy_rate, drift_rate, age_decay, audit_strength, method):
    rng=np.random.default_rng(seed + int(copy_rate*10000)+int(drift_rate*1000)+int(age_decay*100)+int(audit_strength*10))
    n_claims=120
    truth=rng.integers(0,2,size=n_claims).astype(bool)
    n_roots=12
    roots=[{"id":f"R{i}","root":i,"reliability":float(rng.uniform(.56,.78))} for i in range(n_roots)]
    reports=[]; actual_copied=0
    for claim in range(n_claims):
        root_reports={}
        for root in roots:
            if rng.random()>.45: continue
            rel=root["reliability"]
            if rng.random()<drift_rate: rel=max(.51,rel-rng.uniform(.08,.30))
            value=bool(truth[claim] if rng.random()<rel else not truth[claim])
            t=int(rng.integers(0,10))
            rec={"claim":claim,"source":root["id"],"root":root["root"],"value":value,"time":t,"rel":rel,"is_copy":False}
            reports.append(rec); root_reports[root["root"]]=rec
        for j in range(36):
            if rng.random()>.50: continue
            parent=roots[j % n_roots]
            if parent["root"] in root_reports and rng.random()<copy_rate:
                original=root_reports[parent["root"]]
                rec={"claim":claim,"source":f"C{j}","root":parent["root"],"value":original["value"],
                     "time":min(9,original["time"]+1),"rel":original["rel"],"is_copy":True}
                actual_copied+=1
            else:
                rel=max(.51,parent["reliability"]-(rng.uniform(.08,.25) if rng.random()<drift_rate else 0))
                value=bool(truth[claim] if rng.random()<rel else not truth[claim])
                rec={"claim":claim,"source":f"C{j}","root":n_roots+j,"value":value,
                     "time":int(rng.integers(0,10)),"rel":rel,"is_copy":False}
            reports.append(rec)
    audited=set(rng.choice(n_claims,size=int(n_claims*.25),replace=False))
    audits={c:(bool(truth[c]) if rng.random()<audit_strength else not bool(truth[c])) for c in audited}
    predictions={}
    for claim in range(n_claims):
        rr=[r for r in reports if r["claim"]==claim]
        if method=="COUNT":
            score=sum(1 if r["value"] else -1 for r in rr)
        else:
            byroot={}
            for r in rr:
                old=byroot.get(r["root"])
                if old is None or r["time"]>=old["time"]: byroot[r["root"]]=r
            if method=="ROOT_DEDUP":
                score=sum(1 if r["value"] else -1 for r in byroot.values())
            elif method=="WEIGHTED_PROVENANCE":
                score=0.0
                for r in byroot.values():
                    weight=max(.05,2*r["rel"]-1)*np.exp(-age_decay*(9-r["time"]))
                    score+=(1 if r["value"] else -1)*weight
            else: raise ValueError(method)
        if claim in audited:
            score+=(1 if audits[claim] else -1)*(audit_strength*2.0 if method=="WEIGHTED_PROVENANCE" else 1)
        predictions[claim]=score>=0
    acc=np.mean([predictions[i]==truth[i] for i in range(n_claims)])
    audited_acc=np.mean([predictions[i]==truth[i] for i in audited])
    unaudited=[i for i in range(n_claims) if i not in audited]
    unaudited_acc=np.mean([predictions[i]==truth[i] for i in unaudited])
    return dict(seed=seed,copy_rate=copy_rate,drift_rate=drift_rate,age_decay=age_decay,audit_strength=audit_strength,
        method=method,accuracy=acc,audited_accuracy=audited_acc,unaudited_accuracy=unaudited_acc,
        reports=len(reports),actual_copy_fraction=actual_copied/max(1,len(reports)))

def main():
    p=argparse.ArgumentParser();p.add_argument("--replicates",type=int,default=60)
    p.add_argument("--output",default="omega_topology_23_results.csv");a=p.parse_args()
    conditions=[(0.0,0.0,0.0,0.95),(0.6,0.0,0.0,0.95),(0.6,0.25,0.08,0.95),(0.8,0.35,0.15,0.75)]
    methods=["COUNT","ROOT_DEDUP","WEIGHTED_PROVENANCE"]
    rows=[simulate(seed,*c,m) for seed in range(23000,23000+a.replicates) for c in conditions for m in methods]
    df=pd.DataFrame(rows);df.to_csv(a.output,index=False)
    cols=["accuracy","audited_accuracy","unaudited_accuracy","reports","actual_copy_fraction"]
    print(df.groupby(["copy_rate","drift_rate","age_decay","audit_strength","method"])[cols].mean().round(4).to_string())
    print("Runs:",len(df))
if __name__=="__main__":main()
