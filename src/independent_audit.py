"""Independent raw-table reconstruction and fitted-reference checks."""
import json
from pathlib import Path
import joblib
import pandas as pd
import numpy as np
from sklearn.neighbors import LocalOutlierFactor
from sklearn.ensemble import IsolationForest
from scipy.spatial.distance import cdist
from .data_loader import RAW, REPORT, ROOT, OUT, readonly, inventory

D = REPORT/'phase3/v1'
read = lambda p: pd.read_csv(D/(p+'.csv'))
check = lambda a,b: np.testing.assert_allclose(a,b,rtol=1e-8,atol=1e-8,equal_nan=True)


def audit():
    assert inventory()==json.loads((REPORT/'inventory.json').read_text())
    sessions = pd.read_csv(REPORT/'phase2/sessions.csv')
    bins = read('monitor')
    sample = read('event_sample')
    artifact = joblib.load(D/'event.joblib')
    seen = top = flagged = 0
    shares = np.zeros((len(bins),3),dtype=int)
    rng = np.random.default_rng(37)
    for source,group in sessions.groupby('source',sort=False):
        with readonly(RAW/source) as db:
            assert db.execute('pragma quick_check').fetchone()[0]=='ok'
            raw = pd.read_sql_query("""SELECT SetID,Time/10000000.0,d.Chan,Status,Thr*p.[ADC_µV],
                Amp*p.[ADC_µV],RiseT/10.0,Dur/10.0,Eny*p.ADC_TE,SS*p.ADC_SS,
                RMS*p.[ADC_µV]*0.0065536,Counts,TRAI,PCTD,PCTA,PA0
                FROM ae_data d JOIN ae_params p ON d.ParamID=p.ID
                WHERE SetType=2 ORDER BY SetID""",db)
            assert len(raw)==db.execute('SELECT count(*) FROM ae_data WHERE SetType=2').fetchone()[0]
        saved = pd.read_csv(OUT/(source+'.csv.gz')).drop(columns='source')
        raw.columns = saved.columns
        check(raw.to_numpy(float),saved.to_numpy(float))
        seen+=len(raw)
        ceiling = raw.amplitude_uV.ge(99761.598)
        top+=int(ceiling.sum())
        flagged+=int((ceiling & raw.Status.ne(0)).sum())
        for s in group.itertuples():
            f=raw.loc[raw.SetID.between(s.resume_id,s.suspend_id)]
            assert len(f)==s.hits
            subset=f.iloc[np.argsort(rng.random(len(f)))[:400]]
            sampled=sample[sample.session==s.session]
            check(subset.SetID,sampled.SetID)
            check(subset[artifact['columns']],sampled[artifact['columns']])
            w=bins[bins.session==s.session]
            pos=np.searchsorted(w.end_s.to_numpy(),f.time_s,side='right').clip(max=len(w)-1)
            check(np.bincount(pos,minlength=len(w)),w.hits)
            check(np.bincount(pos,f.energy_eu,minlength=len(w)).cumsum(),w.cum_eu)
            check(w.hits/w.seconds,w.hits_per_s)
            x=artifact['scale'].transform(np.log1p(f[artifact['columns']].to_numpy()))
            y=artifact['labels'][cdist(x,artifact['centers'].cluster_centers_).argmin(1)]
            np.add.at(shares,(pos+w.index[0],y),1)
            check(shares[w.index],w[list('ABC')].fillna(0).mul(w.hits,axis=0))
            for k,q in zip(['amp_p10_uV','amp_p50_uV','amp_p90_uV'],[.1,.5,.9]):
                check(f.amplitude_uV.groupby(pos).quantile(q).reindex(range(len(w))),w[k])
            print(source,len(f),flush=True)
    assert seen==1084751
    for level in ['event','window']:
        a=joblib.load(D/(level+'.joblib'))
        t=read(level+'_sample')
        x=np.log1p(t[a['columns']].values)
        z=(x-x.mean(0))/x.std(0)
        eig,v=np.linalg.eigh(np.cov(z.T))
        check(eig[::-1]/eig.sum(),read(level+'_variance').pca)
        check(abs(z@v[:,-2:][:,::-1]),abs(t[['PC1','PC2']].values))
        check(a['labels'][cdist(z,a['centers'].cluster_centers_).argmin(1)],t.signature)
        check(cdist(z,a['centers'].cluster_centers_).min(1).dot(cdist(z,a['centers'].cluster_centers_).min(1)),a['centers'].inertia_)
        print('max final reassignment center offset',level,max(abs(center-z[t.signature==a['labels'][i]].mean(0)).max() for i,center in enumerate(a['centers'].cluster_centers_)))
        # Use the persisted scaler to reproduce threshold ties exactly.
        z=a['scale'].transform(x)
        check(-IsolationForest(n_estimators=64,random_state=37).fit(z).score_samples(z),t.forest)
        check(-LocalOutlierFactor(n_neighbors=25).fit(z).negative_outlier_factor_,t.lof)
        dev=abs(x-np.median(x,0))
        check((dev/(1.4826*np.median(dev,0))).max(1),t.robust)
        scores=t[['forest','lof','robust']].values
        check((scores>=np.percentile(scores,99,axis=0)).sum(1),t.votes)
    rates=bins[['hits_per_s','eu_per_s']].values
    aai=np.log1p(rates/np.median(rates[bins.hits>0],axis=0)).mean(1)/np.log(2)
    check(aai,bins.AAI)
    delta=np.full(len(aai),np.nan)
    for _,w in bins.groupby('session'):
        for i in w.index[3:-2]:
            delta[i]=np.median(aai[i:i+3])-np.median(aai[i-3:i])
    check(delta,bins['shift'])
    check(abs(delta)>=max(1,np.nanpercentile(abs(delta),97.5)),bins.change)
    result=dict(hits=seen,ceiling=top,ceiling_flagged=flagged,shares=shares.sum(0).tolist(),
        S10_population=int(bins[bins.session=='S10'].hits.sum())/seen,S10_sample=float(sample.session.eq('S10').mean()),
        sample_flagged=float(sample.Status.ne(0).mean()),changes=int(bins.change.sum()))
    print(result)
    (ROOT/'.cache/independent.json').write_text(json.dumps(result,indent=2))

if __name__=='__main__':
    audit()
