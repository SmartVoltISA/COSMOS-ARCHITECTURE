#!/usr/bin/env python3
"""OMEGA-TOPOLOGY-04: temporal-order surrogate control. Python 3 + NumPy."""
import argparse, collections, json
import numpy as np

def generate_traces(seed,n=40,walkers=12,steps=1200):
    rng=np.random.default_rng(seed)
    traces=np.zeros((walkers,steps+1),dtype=np.int64)
    pos=rng.integers(0,n,size=walkers); traces[:,0]=pos
    for t in range(steps):
        for w in range(walkers):
            u=int(pos[w])
            v=1 if u==0 else n-2 if u==n-1 else u+(1 if rng.random()<.5 else -1)
            pos[w]=v; traces[w,t+1]=v
    return traces,rng

def simulate(seed,mode,target_additions=None,n=40,walkers=12,steps=1200,
             window=5,decay=.015,reinforce=.25,add_every=5):
    traces,rng=generate_traces(seed,n,walkers,steps)
    signal=traces.copy()
    if mode=="time_shuffled":
        for w in range(walkers): signal[w]=rng.permutation(signal[w])
    adj=[set() for _ in range(n)]; weights={}
    for u in range(n-1):
        adj[u].add(u+1); adj[u+1].add(u); weights[(u,u+1)]=1.
    active_birth={}; completed=[]; created=0; birth_lengths=[]
    random_steps=set(np.linspace(0,steps-1,target_additions,dtype=int)) if mode=="random" and target_additions else set()
    def shortest_path(u,v):
        dist={u:0}; q=[u]
        for x in q:
            if x==v:return dist[x]
            for y in adj[x]:
                if y not in dist:dist[y]=dist[x]+1;q.append(y)
        return None
    for t in range(steps):
        traversed=[]
        for w in range(walkers):
            a,b=map(int,traces[w,t:t+2]); traversed.append((min(a,b),max(a,b)))
        for e in list(weights):weights[e]*=(1-decay)
        for e in traversed:
            if e in weights:weights[e]+=reinforce
        for e in list(weights):
            if abs(e[1]-e[0])!=1 and weights[e]<.12:
                a,b=e;adj[a].remove(b);adj[b].remove(a)
                del weights[e];completed.append(t-active_birth.pop(e))
        add_now=(t%add_every==0) if mode!="random" else t in random_steps
        if add_now and (target_additions is None or created<target_additions):
            scores=collections.Counter()
            if mode in ("ordered","time_shuffled"):
                for w in range(walkers):
                    h=signal[w,max(0,t-window):t+1].tolist()
                    for lag in range(2,len(h)+1):
                        a,b=int(h[-lag]),int(h[-1])
                        if a!=b and b not in adj[a]:scores[(min(a,b),max(a,b))]+=1/(lag-1)
            else:
                cand=[(a,b) for a in range(n) for b in range(a+1,n) if b not in adj[a]]
                if cand:scores[cand[int(rng.integers(len(cand)))]]=1.
            if scores:
                best=max(scores.values());cand=[e for e,s in scores.items() if s==best]
                e=cand[int(rng.integers(len(cand)))];a,b=e;pl=shortest_path(a,b)
                adj[a].add(b);adj[b].add(a);weights[e]=.5
                active_birth[e]=t;birth_lengths.append(pl+1 if pl is not None else None);created+=1
    lifetimes=completed+[steps-active_birth[e] for e in active_birth]
    triangles=sum(1 for a in range(n) for b in adj[a] if b>a for c in adj[b] if c>b and c in adj[a])
    seen={0};q=[0]
    for a in q:
        for b in adj[a]:
            if b not in seen:seen.add(b);q.append(b)
    hist_ok=all(np.array_equal(np.bincount(traces[w],minlength=n),np.bincount(signal[w],minlength=n)) for w in range(walkers))
    return {"seed":seed,"created":created,"deleted":len(completed),"surviving":len(active_birth),
      "cycle_rank":len(weights)-n+1,"triangles":triangles,
      "mean_lifetime":float(np.mean(lifetimes)) if lifetimes else 0.,
      "median_lifetime":float(np.median(lifetimes)) if lifetimes else 0.,
      "mean_birth_cycle_length":float(np.mean([x for x in birth_lengths if x is not None])) if birth_lengths else 0.,
      "connected":len(seen)==n,"visit_histograms_preserved":hist_ok}
def summarize(rows):
    keys=("created","deleted","surviving","cycle_rank","triangles","mean_lifetime","median_lifetime","mean_birth_cycle_length")
    return {k:float(np.mean([r[k] for r in rows])) for k in keys}
def main():
    p=argparse.ArgumentParser();p.add_argument("--seeds",nargs="+",type=int,default=list(range(5000,5020)));args=p.parse_args()
    ordered=[simulate(s,"ordered") for s in args.seeds]
    shuffled=[simulate(s,"time_shuffled",target_additions=ordered[i]["created"]) for i,s in enumerate(args.seeds)]
    random=[simulate(s,"random",target_additions=ordered[i]["created"]) for i,s in enumerate(args.seeds)]
    keys=("triangles","mean_lifetime","median_lifetime","cycle_rank","mean_birth_cycle_length")
    out={"experiment":"OMEGA-TOPOLOGY-04","parameters":{"nodes":40,"walkers":12,"steps":1200,"history_window":5,
      "reinforcement":.25,"decay":.015,"pruning_threshold":.12,"edge_add_attempt_every":5,"seeds":args.seeds,
      "movement":"same exogenous reflected random walks on permanent path in all arms",
      "shuffle":"independent full-sequence permutation per walker; exact per-walker visit counts preserved",
      "control":"new edges do not affect movement; movement-based reinforcement identical across arms"},
      "ordered":summarize(ordered),"time_shuffled":summarize(shuffled),"random_control":summarize(random),
      "paired_ordered_minus_shuffled":{k:float(np.mean([x[k]-y[k] for x,y in zip(ordered,shuffled)])) for k in keys},
      "paired_wins":{"ordered_triangles":sum(x["triangles"]>y["triangles"] for x,y in zip(ordered,shuffled)),
       "ordered_birth_cycle_shorter":sum(x["mean_birth_cycle_length"]<y["mean_birth_cycle_length"] for x,y in zip(ordered,shuffled))},
      "all_creation_counts_matched":all(x["created"]==y["created"]==z["created"] for x,y,z in zip(ordered,shuffled,random)),
      "all_visit_histograms_preserved":all(x["visit_histograms_preserved"] for x in shuffled),
      "all_runs_connected":all(x["connected"] for g in (ordered,shuffled,random) for x in g),
      "per_seed":{"ordered":ordered,"time_shuffled":shuffled,"random_control":random},
      "interpretation_limit":"This isolates temporal ordering in edge selection. Shuffled traces are surrogate sequences, not physical walks. New edges do not affect movement; equal edge lifetimes are expected because reinforcement replays identical fixed-path transitions. No higher-order faces or physical theory are derived."}
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":main()
