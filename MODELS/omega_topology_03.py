#!/usr/bin/env python3
"""OMEGA-TOPOLOGY-03: reinforcement/decay/co-activation graph dynamics."""
import argparse, collections, json
import numpy as np

def simulate(seed, mode, target_additions=None, n=40, walkers=12, steps=1200,
             window=5, decay=0.015, reinforce=0.25, add_every=5):
    rng=np.random.default_rng(seed)
    adj=[set() for _ in range(n)]
    weights={}
    # A tree is the connected, cycle-free initial substrate.
    for u in range(n-1):
        v=u+1
        adj[u].add(v); adj[v].add(u); weights[(u,v)]=1.0
    positions=rng.integers(0,n,size=walkers)
    histories=[collections.deque([int(x)],maxlen=window+1) for x in positions]
    active_birth={}; completed_lifetimes=[]; birth_cycle_lengths=[]; created=0

    def shortest_path_length(start, goal):
        distance={start:0}; queue=[start]
        for x in queue:
            if x==goal: return distance[x]
            for y in adj[x]:
                if y not in distance:
                    distance[y]=distance[x]+1; queue.append(y)
        return None

    random_steps=set(np.linspace(0,steps-1,target_additions,dtype=int)) \
        if mode=="random" and target_additions else set()

    for t in range(steps):
        traversed=[]
        for w in range(walkers):
            u=int(positions[w]); neighbors=sorted(adj[u])
            probabilities=np.array([
                max(weights[(min(u,v),max(u,v))],0.01) for v in neighbors
            ],dtype=float)
            probabilities/=probabilities.sum()
            v=int(rng.choice(neighbors,p=probabilities))
            traversed.append((min(u,v),max(u,v)))
            positions[w]=v; histories[w].append(v)

        # Global decay followed by reinforcement of traversed edges.
        for edge in list(weights): weights[edge]*=(1.0-decay)
        for edge in traversed: weights[edge]=weights.get(edge,0.0)+reinforce

        # Dynamic edges can disappear; the initial tree remains as substrate.
        for edge in list(weights):
            if abs(edge[1]-edge[0])!=1 and weights[edge]<0.12:
                u,v=edge; adj[u].remove(v); adj[v].remove(u)
                del weights[edge]
                completed_lifetimes.append(t-active_birth.pop(edge))

        add_now=(t%add_every==0) if mode=="local" else (t in random_steps)
        if add_now and (target_additions is None or created<target_additions):
            scores=collections.Counter()
            if mode=="local":
                # Candidate edges come from temporal co-activation only.
                # No target cycle length or graph-distance criterion is used.
                for history in histories:
                    h=list(history)
                    for lag in range(2,len(h)+1):
                        u,v=h[-lag],h[-1]
                        if u!=v and v not in adj[u]:
                            scores[(min(u,v),max(u,v))]+=1.0/(lag-1)
            else:
                candidates=[(u,v) for u in range(n) for v in range(u+1,n)
                            if v not in adj[u]]
                if candidates:
                    pair=candidates[int(rng.integers(len(candidates)))]
                    scores[pair]=1.0
            if scores:
                best_score=max(scores.values())
                best=[edge for edge,value in scores.items() if value==best_score]
                edge=best[int(rng.integers(len(best)))]
                u,v=edge
                path_length=shortest_path_length(u,v)
                adj[u].add(v); adj[v].add(u); weights[edge]=0.5
                active_birth[edge]=t; birth_cycle_lengths.append(path_length+1)
                created+=1

    lifetimes=completed_lifetimes+[steps-active_birth[e] for e in active_birth]
    live=list(active_birth)
    edge_count=len(weights)
    triangles=sum(
        1 for u in range(n) for v in adj[u] if v>u
        for w in adj[v] if w>v and w in adj[u]
    )
    seen={0}; queue=[0]
    for u in queue:
        for v in adj[u]:
            if v not in seen: seen.add(v); queue.append(v)

    return {
        "seed":seed, "edges":edge_count, "cycle_rank":edge_count-n+1,
        "triangles":triangles, "created":created, "deleted":len(completed_lifetimes),
        "surviving_added":len(live),
        "mean_lifetime":float(np.mean(lifetimes)) if lifetimes else 0.0,
        "median_lifetime":float(np.median(lifetimes)) if lifetimes else 0.0,
        "mean_birth_cycle_length":float(np.mean(birth_cycle_lengths))
            if birth_cycle_lengths else 0.0,
        "connected":len(seen)==n
    }

def summarize(rows):
    keys=("edges","cycle_rank","triangles","created","deleted","surviving_added",
          "mean_lifetime","median_lifetime","mean_birth_cycle_length")
    return {key:float(np.mean([row[key] for row in rows])) for key in keys}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--seeds",nargs="+",type=int,default=list(range(4000,4020)))
    args=parser.parse_args()
    local=[simulate(seed,"local") for seed in args.seeds]
    # Paired null: same seed and exact same number of edge-creation events per run.
    random_control=[
        simulate(seed,"random",target_additions=local[i]["created"])
        for i,seed in enumerate(args.seeds)
    ]
    output={
        "experiment":"OMEGA-TOPOLOGY-03",
        "parameters":{"nodes":40,"initial_graph":"path/tree; 39 edges, zero cycle rank",
            "walkers":12,"steps":1200,"history_window":5,"reinforcement":0.25,
            "global_decay":0.015,"dynamic_edge_prune_threshold":0.12,
            "local_candidate_rule":"temporal co-activation of node pairs in walker histories",
            "local_add_attempt_every":5,"seeds":args.seeds},
        "local":summarize(local),"random_matched_control":summarize(random_control),
        "paired_differences_local_minus_random":{
            key:float(np.mean([a[key]-b[key] for a,b in zip(local,random_control)]))
            for key in ("triangles","mean_lifetime","median_lifetime",
                        "mean_birth_cycle_length","deleted","surviving_added","cycle_rank")
        },
        "local_per_seed":local,"random_per_seed":random_control,
        "all_graphs_connected":all(x["connected"] for x in local+random_control),
        "interpretation_limit":"Local candidates are selected by temporal co-activation, not by target cycle size. Cycles arise when a new edge connects already connected nodes. This is a toy graph mechanism, not an Ω derivation or physical theory."
    }
    print(json.dumps(output,indent=2,sort_keys=True))

if __name__=="__main__": main()
