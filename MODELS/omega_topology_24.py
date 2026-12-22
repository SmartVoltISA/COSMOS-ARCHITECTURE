import numpy as np, pandas as pd
from collections import defaultdict
SEEDS=60
NCLAIMS=120
NHONEST=8
NADV=8
CONDS={
 "baseline": dict(target_frac=0.0, mimic=False, adapt=False),
 "collusion": dict(target_frac=0.35, mimic=False, adapt=False),
 "identity_mimic": dict(target_frac=0.35, mimic=True, adapt=False),
 "adaptive_after_audit": dict(target_frac=0.35, mimic=True, adapt=True),
}
METHODS=["COUNT","CLAIMED_ROOT_DEDUP","PATTERN_CLUSTER","AUDIT_REWEIGHT"]

def make_run(seed, cond):
    rng=np.random.default_rng(seed)
    truth=rng.choice([-1,1], size=NCLAIMS)
    reports=[]
    for s in range(NHONEST):
        for c in range(NCLAIMS):
            if rng.random()<0.68:
                v=truth[c] if rng.random()<0.79 else -truth[c]
                reports.append((f"H{s}",f"H{s}",c,int(v),0))
    audited=set(rng.choice(NCLAIMS, size=30, replace=False).tolist())
    audit={c:int(truth[c] if rng.random()<0.92 else -truth[c]) for c in audited}
    target_n=int(NCLAIMS*cond["target_frac"])
    targets=set(rng.choice(NCLAIMS,size=target_n,replace=False).tolist()) if target_n else set()
    for s in range(NADV):
        for c in range(NCLAIMS):
            if c in targets:
                v=int(-truth[c])
                if cond["adapt"] and c in audited:
                    continue
                if rng.random()<0.9:
                    root=f"FAKE{s}" if cond["mimic"] else "ADV_ROOT"
                    reports.append((f"A{s}",root,c,v,0))
            elif rng.random()<0.20:
                v=int(truth[c] if rng.random()<0.65 else -truth[c])
                root=f"FAKE{s}" if cond["mimic"] else "ADV_ROOT"
                reports.append((f"A{s}",root,c,v,0))
    return truth,reports,audit,audited

def source_vectors(reports):
    d=defaultdict(dict)
    for s,r,c,v,p in reports:
        d[s][c]=v
    return d

def pattern_groups(reports):
    vec=source_vectors(reports)
    srcs=list(vec)
    parent={s:s for s in srcs}
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]; x=parent[x]
        return x
    for i,a in enumerate(srcs):
        for b in srcs[i+1:]:
            common=set(vec[a])&set(vec[b])
            if len(common)>=8:
                agree=sum(vec[a][c]==vec[b][c] for c in common)/len(common)
                if agree>=0.82:
                    ra,rb=find(a),find(b)
                    if ra!=rb: parent[rb]=ra
    return {s:find(s) for s in srcs}

def predict(truth,reports,audit,method):
    byclaim=defaultdict(list)
    for s,root,c,v,p in reports: byclaim[c].append((s,root,v))
    pred=np.zeros(len(truth),dtype=int)
    clusters=pattern_groups(reports) if method=="PATTERN_CLUSTER" else {}
    trust={}
    if method=="AUDIT_REWEIGHT":
        src=source_vectors(reports)
        for s,vec in src.items():
            seen=[c for c in audit if c in vec]
            if seen:
                acc=np.mean([vec[c]==audit[c] for c in seen])
                trust[s]=max(0.05, 2*acc-1)
            else: trust[s]=0.25
    for c in range(len(truth)):
        vals=byclaim[c]
        if method=="COUNT":
            score=sum(v for s,r,v in vals)
        elif method=="CLAIMED_ROOT_DEDUP":
            per={}
            for s,r,v in vals: per.setdefault(r,[]).append(v)
            score=sum(np.sign(np.mean(vs)) for vs in per.values())
        elif method=="PATTERN_CLUSTER":
            per=defaultdict(list)
            for s,r,v in vals: per[clusters.get(s,s)].append(v)
            score=sum(np.sign(np.mean(vs)) for vs in per.values())
        else:
            score=sum(trust.get(s,0.25)*v for s,r,v in vals)
            if c in audit: score += 3*audit[c]
        pred[c]=1 if score>=0 else -1
    return pred

def run():
    rows=[]
    for ci,(cond_name,cond) in enumerate(CONDS.items()):
        for seed_i in range(SEEDS):
            seed=20261224+seed_i
            truth,reports,audit,audited=make_run(seed+ci*10000,cond)
            for method in METHODS:
                pred=predict(truth,reports,audit,method)
                acc=float(np.mean(pred==truth))
                audited_acc=float(np.mean(pred[list(audited)]==truth[list(audited)]))
                unaudited=[c for c in range(NCLAIMS) if c not in audited]
                unaud_acc=float(np.mean(pred[unaudited]==truth[unaudited]))
                rows.append(dict(condition=cond_name,seed=seed,method=method,accuracy=acc,
                                 audited_accuracy=audited_acc,unaudited_accuracy=unaud_acc,
                                 reports=len(reports),sources=len(set(r[0] for r in reports))))
    df=pd.DataFrame(rows)
    df.to_csv("/mnt/data/omega_topology_24_results.csv",index=False)
    summary=df.groupby(["condition","method"])[["accuracy","audited_accuracy","unaudited_accuracy","reports"]].mean().reset_index()
    summary.to_csv("/mnt/data/omega_topology_24_summary.csv",index=False)
    print(summary.to_string(index=False))
    rng=np.random.default_rng(240024)
    pairs=[]
    for cond in CONDS:
        sub=df[df.condition==cond].pivot(index="seed",columns="method",values="accuracy")
        for a,b in [("PATTERN_CLUSTER","COUNT"),("AUDIT_REWEIGHT","COUNT"),("CLAIMED_ROOT_DEDUP","COUNT"),("PATTERN_CLUSTER","CLAIMED_ROOT_DEDUP"),("PATTERN_CLUSTER","AUDIT_REWEIGHT")]:
            diff=(sub[a]-sub[b]).to_numpy()
            boots=np.mean(rng.choice(diff,(10000,len(diff)),replace=True),axis=1)
            lo,hi=np.quantile(boots,[.025,.975])
            pairs.append(dict(condition=cond,comparison=f"{a} - {b}",mean_diff=float(np.mean(diff)),ci_low=float(lo),ci_high=float(hi)))
    pd.DataFrame(pairs).to_csv("/mnt/data/omega_topology_24_paired.csv",index=False)
    print("\nPAIRED\n",pd.DataFrame(pairs).to_string(index=False))
if __name__=="__main__": run()
