#!/usr/bin/env python3
"""Ω-Topology-22: temporal facts, explicit negation, provenance-aware revision.
Synthetic computational experiment; requires numpy, pandas, networkx.
"""
import argparse
import numpy as np
import pandas as pd
import networkx as nx
U=(False,False); T=(True,False); F=(False,True); C=(True,True)
def neg(x): return (x[1],x[0])
def conj(a,b): return (a[0] and b[0], a[1] or b[1])
def disj(a,b): return (a[0] or b[0], a[1] and b[1])
def build(seed,nb=24,nd=72):
 r=np.random.default_rng(seed); bases=[f"B{i}" for i in range(nb)]
 truth={b:bool(r.integers(2)) for b in bases}; rules={}; nodes=bases[:]
 for i in range(nd):
  d=f"D{i}"; alts=[]
  for _ in range(int(r.integers(1,3))):
   width=int(r.integers(1,3)); parents=list(r.choice(nodes,size=min(width,len(nodes)),replace=False))
   alts.append(tuple((p,bool(r.random()<.20)) for p in parents))
  rules[d]=alts; nodes.append(d)
 ds=list(rules)
 for _ in range(7):
  a,b=r.choice(ds,size=2,replace=False); ia=int(r.integers(len(rules[a]))); ib=int(r.integers(len(rules[b])))
  rules[a][ia]=tuple(dict.fromkeys(rules[a][ia]+((b,bool(r.random()<.25)),)))
  rules[b][ib]=tuple(dict.fromkeys(rules[b][ib]+((a,bool(r.random()<.25)),)))
 return bases,truth,rules
def eval_fp(bases,base_evidence,rules,max_iter=500):
 vals={b:base_evidence[b] for b in bases}; vals.update({d:U for d in rules})
 for it in range(max_iter):
  nxt=dict(vals)
  for d,alts in rules.items():
   out=F
   for alt in alts:
    term=T
    for parent,is_neg in alt:
     v=vals[parent]
     if is_neg:v=neg(v)
     term=conj(term,v)
    out=disj(out,term)
   nxt[d]=out
  if nxt==vals:return vals,it+1,True
  vals=nxt
 return vals,max_iter,False
def graph_of(bases,rules):
 g=nx.DiGraph();g.add_nodes_from(bases)
 for d,alts in rules.items():
  g.add_node(d)
  for alt in alts:
   for p,_ in alt:g.add_edge(p,d)
 return g
def run(seed,change_rate,audit_error,delay,method):
 rng=np.random.default_rng(seed+int(change_rate*10000)+int(audit_error*1000)+delay*31)
 bases,truth,rules=build(seed);g=graph_of(bases,rules);initial={};provenance={}
 for b in bases:
  reports=[]
  for j in range(int(rng.integers(2,5))):
   val=truth[b] if rng.random()>=audit_error else not truth[b]
   reports.append((val,f"S{j}",0))
  provenance[b]=reports
  initial[b]=(any(v for v,_,_ in reports),any(not v for v,_,_ in reports))
 before,_,conv0=eval_fp(bases,initial,rules)
 changed=list(rng.choice(bases,size=max(1,int(len(bases)*change_rate)),replace=False))
 new_truth=dict(truth)
 for b in changed:new_truth[b]=not new_truth[b]
 audited={}
 for b in changed:
  observed=new_truth[b] if rng.random()>=audit_error else not new_truth[b]
  audited[b]=(observed,"S0",5+delay)
 decision_time=8;current=dict(initial)  # fixed evaluation time; delayed audits may not yet have arrived
 if method=="REPLACE_SOURCE":
  for b,(v,src,t) in audited.items():
   if t<=decision_time:current[b]=(v,not v)
 elif method=="PROVENANCE":
  for b,(v,src,t) in audited.items():
   if t<=decision_time:
    revised=[(old,source,stamp) for old,source,stamp in provenance[b] if source!=src]
    revised.append((v,src,t))
    current[b]=(any(old for old,_,_ in revised),any(not old for old,_,_ in revised))
 elif method!="NO_REVISION":raise ValueError(method)
 after,iterations,converged=eval_fp(bases,current,rules)
 clean={b:(T if new_truth[b] else F) for b in bases}
 oracle,_,oracle_conv=eval_fp(bases,clean,rules);derived=list(rules)
 state_mismatch=sum(after[d]!=oracle[d] for d in derived)
 before_mismatch=sum(before[d]!=oracle[d] for d in derived)
 true_affected={d for d in derived if before[d]!=oracle[d]}
 predicted=set()
 for b in changed:predicted.update(nx.descendants(g,b))
 predicted &= set(derived)
 tp=len(predicted&true_affected);fp=len(predicted-true_affected);fn=len(true_affected-predicted)
 precision=tp/(tp+fp) if tp+fp else 1.;recall=tp/(tp+fn) if tp+fn else 1.
 collateral=sum(after[d]!=oracle[d] for d in derived if d not in predicted)
 return dict(seed=seed,change_rate=change_rate,audit_error=audit_error,delay=delay,method=method,
  converged=converged,oracle_converged=oracle_conv,state_mismatches=state_mismatch,
  before_mismatches=before_mismatch,true_affected=len(true_affected),predicted_affected=len(predicted),
  impact_precision=precision,impact_recall=recall,collateral_mismatches=collateral,
  unknown=sum(after[d]==U for d in derived),conflict=sum(after[d]==C for d in derived),
  true_count=sum(after[d]==T for d in derived),false_count=sum(after[d]==F for d in derived),iterations=iterations)
def main():
 p=argparse.ArgumentParser();p.add_argument("--replicates",type=int,default=80);p.add_argument("--output",default="omega_topology_22_results.csv");a=p.parse_args()
 conditions=[(.10,.05,1),(.25,.15,3),(.40,.25,6)];methods=["NO_REVISION","REPLACE_SOURCE","PROVENANCE"]
 rows=[run(seed,c[0],c[1],c[2],m) for seed in range(22000,22000+a.replicates) for c in conditions for m in methods]
 df=pd.DataFrame(rows);df.to_csv(a.output,index=False)
 cols=["converged","state_mismatches","before_mismatches","impact_precision","impact_recall","collateral_mismatches","unknown","conflict","iterations"]
 print(df.groupby(["change_rate","audit_error","delay","method"])[cols].mean().round(4).to_string());print("Runs:",len(df))
if __name__=="__main__":main()
