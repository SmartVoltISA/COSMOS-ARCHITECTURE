import numpy as np, pandas as pd
from itertools import product

def laplacian_periodic(u):
    out=np.zeros_like(u)
    for ax in range(u.ndim):
        out += np.roll(u,1,axis=ax)+np.roll(u,-1,axis=ax)-2*u
    return out

def source_coords(dim, placement):
    if dim==2:
        return [(7,7),(7,32),(32,7),(32,32)] if placement=="distributed" else [(18,18),(19,18),(18,19),(19,19)]
    return [(4,4,4),(4,15,15),(15,4,15),(15,15,4)] if placement=="distributed" else [(9,9,9),(10,9,9),(9,10,9),(9,9,10)]

def freq_set(kind):
    return {"same":np.array([.045]*4),"harmonic":np.array([.025,.05,.075,.10]),"incommensurate":np.array([.037,.053,.071,.089])}[kind]

def phase_set(kind,rng):
    return {"aligned":np.zeros(4),"spread":np.array([0,np.pi/2,np.pi,3*np.pi/2]),"random":rng.uniform(0,2*np.pi,4)}[kind]

def run(dim,freq_kind,phase_kind,placement,seed,steps=600):
    rng=np.random.default_rng(seed); shape=(40,40) if dim==2 else (20,20,20)
    coords=source_coords(dim,placement); freqs=freq_set(freq_kind); phases=phase_set(phase_kind,rng)
    c,dt,damp=.52,.16,.035
    up=np.zeros(shape,dtype=np.float32); u=np.zeros(shape,dtype=np.float32)
    energies=[]; snaps=[]
    for t in range(steps):
        forcing=np.zeros(shape,dtype=np.float32); ramp=min(1.,(t+1)/35)
        for j,coord in enumerate(coords):
            forcing[coord]+=.012*np.sin(2*np.pi*freqs[j]*t*dt+phases[j])*ramp
        lap=laplacian_periodic(u); un=2*u-up+(c*dt)**2*lap-damp*dt*(u-up)+forcing
        up,u=u,un.astype(np.float32)
        if t>=steps//2:
            energies.append(float(np.mean(u*u)))
            if t%5==0: snaps.append(u.copy())
    snaps=np.stack(snaps)
    def lag_corr(lag):
        vals=[]
        for i in range(len(snaps)-lag):
            a=snaps[i].ravel(); b=snaps[i+lag].ravel()
            if a.std()>1e-12 and b.std()>1e-12: vals.append(np.corrcoef(a,b)[0,1])
        return float(np.mean(vals))
    rms=np.sqrt(np.mean(snaps**2,axis=0)); flat=rms.ravel(); q=np.quantile(flat,.9)
    return dict(dim=dim,frequency=freq_kind,phase=phase_kind,placement=placement,seed=seed,
      mean_energy=np.mean(energies),energy_cv=np.std(energies)/(np.mean(energies)+1e-12),
      corr_lag_5=lag_corr(1),corr_lag_25=lag_corr(5),corr_lag_50=lag_corr(10),
      spatial_cv=flat.std()/(flat.mean()+1e-12),
      top10_energy_share=np.sum(flat[flat>=q]**2)/(np.sum(flat**2)+1e-12))

def main():
    rows=[]
    for dim,f,p,place,si in product([2,3],["same","harmonic","incommensurate"],
                                    ["aligned","spread","random"],["clustered","distributed"],range(8)):
        seed=90000+dim*10000+si*101+["same","harmonic","incommensurate"].index(f)*17+["aligned","spread","random"].index(p)*7+["clustered","distributed"].index(place)*3
        rows.append(run(dim,f,p,place,seed))
    df=pd.DataFrame(rows); df.to_csv("/mnt/data/omega_light_02_results.csv",index=False)
    sm=df.groupby(["dim","frequency","phase","placement"]).agg(
      mean_energy=("mean_energy","mean"),energy_cv=("energy_cv","mean"),
      corr_lag_5=("corr_lag_5","mean"),corr_lag_25=("corr_lag_25","mean"),
      corr_lag_50=("corr_lag_50","mean"),spatial_cv=("spatial_cv","mean"),
      top10_energy_share=("top10_energy_share","mean")).reset_index()
    sm.to_csv("/mnt/data/omega_light_02_summary.csv",index=False)
    for dim in [2,3]:
        d=sm[sm.dim==dim].copy()
        for col in ["corr_lag_25","corr_lag_50"]:
            d[col+"_z"]=(d[col]-d[col].mean())/(d[col].std()+1e-12)
        d["balance_score"]=.5*d["corr_lag_25_z"]+.5*d["corr_lag_50_z"]-.25*d["energy_cv"]
        d.sort_values("balance_score",ascending=False).to_csv(f"/mnt/data/omega_light_02_rank_{dim}d.csv",index=False)

if __name__=="__main__": main()
