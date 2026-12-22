#!/usr/bin/env python3
"""Ω-Topology-16: temporal evidence, silence, contradiction, and dependency refresh.

Synthetic dynamic knowledge model. Silence is not treated as falsity.
Modes:
- retain: retain accumulated evidence during silence;
- decay: clear evidence after 30 ticks without a new report;
- timeweight: exponentially discount evidence during silence.
States: TRUE, FALSE, UNKNOWN, CONFLICT.
Requires Python 3, numpy, pandas.
"""
import argparse
import numpy as np
import pandas as pd

def run(seed, mode, ticks=180, n_base=32, n_derived=90):
    rng=np.random.default_rng(seed)
    truth={f"B{i}":bool(rng.random()<0.7) for i in range(n_base)}
    rules={}; available=list(truth)
    for j in range(n_derived):
        child=f"D{j}"; child_rules=[]
        for _ in range(int(rng.integers(1,3))):
            k=int(rng.integers(1,3))
            child_rules.append(tuple(rng.choice(available,size=min(k,len(available)),replace=False)))
        rules[child]=child_rules
        truth[child]=any(all(truth[parent] for parent in rule) for rule in child_rules)
        available.append(child)
    blackout=set(rng.choice(list(truth)[:n_base],size=n_base//2,replace=False))
    conflict_facts=set(rng.choice(list(truth)[:n_base],size=n_base//4,replace=False))
    events=[]
    for fact in list(truth)[:n_base]:
        for tick in range(int(rng.integers(0,20)),ticks,18):
            if fact in blackout and 65<=tick<=135: continue
            events.append((tick,fact,truth[fact],0.9))
        if fact in conflict_facts:
            events.extend([(42,fact,not truth[fact],0.95),(48,fact,not truth[fact],0.95)])
    events.sort()
    positive={fact:0.0 for fact in list(truth)[:n_base]}
    negative={fact:0.0 for fact in positive}
    last_seen={fact:None for fact in positive}
    history=[]
    for tick in range(ticks):
        for event_tick,fact,value,weight in events:
            if event_tick==tick:
                target=positive if value else negative
                target[fact]+=weight; last_seen[fact]=tick
        base_states={}
        for fact in positive:
            age=tick-last_seen[fact] if last_seen[fact] is not None else tick
            pos,neg=positive[fact],negative[fact]
            if mode=="decay" and age>30: pos=neg=0.0
            elif mode=="timeweight" and age>0:
                factor=np.exp(-0.006*age); pos*=factor; neg*=factor
            if pos>=1.5 and neg>=1.5: base_states[fact]="C"
            elif pos>=1.5 and pos>neg*1.5: base_states[fact]="T"
            elif neg>=1.5 and neg>pos*1.5: base_states[fact]="F"
            else: base_states[fact]="U"
        derived_states={node:"U" for node in rules}
        for _ in range(50):
            new=derived_states.copy()
            for node,alternatives in rules.items():
                values=[]
                for rule in alternatives:
                    parents=[base_states.get(p,derived_states.get(p,"U")) for p in rule]
                    values.append("F" if "F" in parents else "C" if "C" in parents else "T" if all(v=="T" for v in parents) else "U")
                new[node]="T" if "T" in values else "C" if "C" in values else "F" if all(v=="F" for v in values) else "U"
            if new==derived_states: break
            derived_states=new
        all_states={**base_states,**derived_states}
        resolved=[node for node,value in all_states.items() if value in ("T","F")]
        accuracy=(sum((all_states[node]=="T")==truth[node] for node in resolved)/len(resolved)) if resolved else np.nan
        history.append((accuracy,len(resolved)/len(all_states),sum(v=="U" for v in all_states.values()),sum(v=="C" for v in all_states.values())))
    arr=np.asarray(history,float)
    return {"seed":seed,"mode":mode,"mean_accuracy":np.nanmean(arr[:,0]),"mean_coverage":np.mean(arr[:,1]),
            "mean_unknown":np.mean(arr[:,2]),"mean_conflict":np.mean(arr[:,3]),
            "pre_coverage":np.mean(arr[50:65,1]),"blackout_coverage":np.mean(arr[80:130,1]),
            "post_coverage":np.mean(arr[150:175,1]),"final_accuracy":arr[-1,0],"final_coverage":arr[-1,1]}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--replicates",type=int,default=100)
    parser.add_argument("--ticks",type=int,default=180)
    parser.add_argument("--output",default="omega_topology_16_results.csv")
    args=parser.parse_args()
    rows=[run(seed,mode,args.ticks) for seed in range(161000,161000+args.replicates) for mode in ("retain","decay","timeweight")]
    frame=pd.DataFrame(rows); frame.to_csv(args.output,index=False)
    cols=["mean_accuracy","mean_coverage","mean_unknown","mean_conflict","pre_coverage","blackout_coverage","post_coverage","final_accuracy","final_coverage"]
    print(frame.groupby("mode")[cols].mean().round(4).to_string())
    print(f"Runs: {len(frame)}; paired seeds: {args.replicates}; ticks={args.ticks}")
if __name__=="__main__": main()
