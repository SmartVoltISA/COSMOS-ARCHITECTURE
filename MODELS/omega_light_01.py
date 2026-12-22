import numpy as np, pandas as pd

def laplacian_periodic(u):
    out=np.zeros_like(u)
    for ax in range(u.ndim):
        out += np.roll(u,1,axis=ax)+np.roll(u,-1,axis=ax)-2*u
    return out

def run_wave(dim, condition, seed, steps=700):
    rng=np.random.default_rng(seed)
    shape=(40,40) if dim==2 else (20,20,20)
    c,dt,damp=0.55,0.18,0.025
    coords=[(8,8),(8,30),(30,8),(30,30)] if dim==2 else [(5,5,5),(5,15,15),(15,5,15),(15,15,5)]
    freqs=np.array([0.035,0.047,0.061,0.079])
    phases=rng.uniform(0,2*np.pi,size=4)
    u_prev=np.zeros(shape,dtype=np.float32);u=np.zeros(shape,dtype=np.float32)
    energies=[];snaps=[]
    for t in range(steps):
        forcing=np.zeros(shape,dtype=np.float32);ramp=min(1.0,(t+1)/40)
        for j,coord in enumerate(coords):
            if condition=="single":
                f=freqs[0];ph=phases[j];val=0.02*np.sin(2*np.pi*f*t*dt+ph)
            elif condition=="multifrequency":
                f=freqs[j];ph=phases[j];val=0.02*np.sin(2*np.pi*f*t*dt+ph)
            elif condition=="phase_scramble":
                f=freqs[j];ph=rng.uniform(0,2*np.pi);val=0.02*np.sin(2*np.pi*f*t*dt+ph)
            else:
                val=0.02*rng.normal()
            forcing[coord]+=val*ramp
        lap=laplacian_periodic(u)
        un=2*u-u_prev+(c*dt)**2*lap-damp*dt*(u-u_prev)+forcing
        u_prev,u=u,un.astype(np.float32)
        if t>=steps//2:
            energies.append(float(np.mean(u*u)))
            if t%10==0:snaps.append(u.copy())
    snaps=np.stack(snaps)
    corrs=[np.corrcoef(a.ravel(),b.ravel())[0,1] for a,b in zip(snaps[:-1],snaps[1:])]
    rms=np.sqrt(np.mean(snaps**2,axis=0));flat=rms.ravel();q=np.quantile(flat,.9)
    return dict(dim_space=dim,condition=condition,seed=seed,mean_energy=np.mean(energies),
      persistence=np.mean(corrs),rms_cv=flat.std()/(flat.mean()+1e-12),
      top_decile_energy_share=np.sum(flat[flat>=q]**2)/(np.sum(flat**2)+1e-12))

def main():
    rows=[]
    for dim in [2,3]:
        for seed_i in range(30):
            seed=seed_i+5000*dim
            for cond in ["single","multifrequency","phase_scramble","noise"]:
                rows.append(run_wave(dim,cond,seed))
    df=pd.DataFrame(rows);df.to_csv("/mnt/data/omega_light_01_results.csv",index=False)
    summary=df.groupby(["dim_space","condition"]).agg(
      mean_energy=("mean_energy","mean"),persistence=("persistence","mean"),
      rms_cv=("rms_cv","mean"),top_decile_energy_share=("top_decile_energy_share","mean")
    ).reset_index()
    summary.to_csv("/mnt/data/omega_light_01_summary.csv",index=False)
    rng=np.random.default_rng(424201);paired=[]
    for dim in [2,3]:
        sub=df[df.dim_space==dim].pivot(index="seed",columns="condition",values="persistence")
        for a,b in [("multifrequency","noise"),("multifrequency","phase_scramble"),("multifrequency","single")]:
            d=(sub[a]-sub[b]).to_numpy();boots=np.mean(rng.choice(d,(10000,len(d)),replace=True),axis=1)
            lo,hi=np.quantile(boots,[.025,.975])
            paired.append(dict(dimension=f"{dim}D space",comparison=f"{a} - {b}",mean_difference=d.mean(),ci_low=lo,ci_high=hi))
    pd.DataFrame(paired).to_csv("/mnt/data/omega_light_01_paired.csv",index=False)
if __name__=="__main__":main()
