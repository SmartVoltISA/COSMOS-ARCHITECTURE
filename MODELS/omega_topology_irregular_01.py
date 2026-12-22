#!/usr/bin/env python3
"""Irregular cubical subcomplex extension of OMEGA-TOPOLOGY-01. NumPy only."""
import itertools, json
import numpy as np

def build(cubes):
    V,E,F=set(),set(),set()
    for cube in cubes:
        b=list(cube)
        for bits in itertools.product((0,1),repeat=3):
            V.add(tuple(b[q]+bits[q] for q in range(3)))
        for axis in range(3):
            other=[q for q in range(3) if q!=axis]
            for bits in itertools.product((0,1),repeat=2):
                p=b.copy()
                for q,bit in zip(other,bits): p[q]+=bit
                E.add((axis,*p))
            for side in (0,1):
                p=b.copy(); p[axis]+=side; F.add((axis,*p))
    V,E,F=sorted(V),sorted(E),sorted(F)
    vi={v:i for i,v in enumerate(V)}; ei={e:i for i,e in enumerate(E)}
    B1=np.zeros((len(V),len(E)),dtype=np.int64)
    for j,(a,x,y,z) in enumerate(E):
        p=[x,y,z]; q=p.copy(); q[a]+=1
        B1[vi[tuple(q)],j]=1; B1[vi[tuple(p)],j]=-1
    B2=np.zeros((len(E),len(F)),dtype=np.int64)
    for j,(n,x,y,z) in enumerate(F):
        if n==0: loop=[((1,x,y,z),1),((2,x,y+1,z),1),((1,x,y,z+1),-1),((2,x,y,z),-1)]
        elif n==1: loop=[((2,x,y,z),1),((0,x,y,z+1),1),((2,x+1,y,z),-1),((0,x,y,z),-1)]
        else: loop=[((0,x,y,z),1),((1,x+1,y,z),1),((0,x,y+1,z),-1),((1,x,y,z),-1)]
        for e,s in loop:
            if e not in ei: raise ValueError(f"Missing boundary edge: {e}")
            B2[ei[e],j]=s
    return V,E,F,B1,B2

def main():
    seed=20261223; rng=np.random.default_rng(seed)
    universe=list(itertools.product(range(4),repeat=3))
    cubes=[c for c in universe if rng.random()>.35]
    V,E,F,B1,B2=build(cubes)
    A=rng.normal(size=len(E)); chi=rng.normal(size=len(V))
    field=B2.T@A; changed=B2.T@(A+B1.T@chi)
    err=float(np.max(np.abs(changed-field)))
    chain=int(np.abs(B1@B2).sum())
    bad=B2.copy(); r,c=np.argwhere(bad!=0)[0]; bad[r,c]*=-1
    bad_chain=int(np.abs(B1@bad).sum())
    bad_err=float(np.max(np.abs(bad.T@(A+B1.T@chi)-bad.T@A)))
    rank1=int(np.linalg.matrix_rank(B1.astype(float),tol=1e-8))
    rank2=int(np.linalg.matrix_rank(B2.astype(float),tol=1e-8))
    reps=[]
    for s in range(20):
        rg=np.random.default_rng(9000+s)
        cc=[c for c in universe if rg.random()>.35]
        v,e,f,b1,b2=build(cc)
        sr=np.random.default_rng(12000+s)
        a=sr.normal(size=len(e)); x=sr.normal(size=len(v))
        reps.append({"seed":s,"cubes":len(cc),"boundary_squared_l1":int(np.abs(b1@b2).sum()),
                     "gauge_error":float(np.max(np.abs(b2.T@(a+b1.T@x)-b2.T@a)))})
    print(json.dumps({
      "experiment":"OMEGA-TOPOLOGY-01-IRREGULAR","seed":seed,"universe_cubes":64,
      "selected_cubes":len(cubes),"vertices":len(V),"edges":len(E),"faces":len(F),
      "boundary_squared_l1":chain,"gauge_error":err,"rank_boundary_1":rank1,
      "rank_boundary_2":rank2,"betti_0":len(V)-rank1,"betti_1":len(E)-rank1-rank2,
      "negative_control_boundary_squared_l1":bad_chain,"negative_control_gauge_error":bad_err,
      "replication_count":len(reps),
      "replication_max_boundary_squared_l1":max(x["boundary_squared_l1"] for x in reps),
      "replication_max_gauge_error":max(x["gauge_error"] for x in reps),
      "replication_cube_count_range":[min(x["cubes"] for x in reps),max(x["cubes"] for x in reps)],
      "replications":reps},indent=2))

if __name__=="__main__": main()
