"""CPU pipeline with bounded sampling, grouped evaluation and full hit scoring."""
import time
START = time.perf_counter()
import json
import hashlib
import psutil
import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits
from .data_loader import OUT, REPORT, inventory
from .signatures import C,D,SEED,K,evaluate

P = REPORT/'phase2'
S = pd.read_csv(P/'sessions.csv')
W = pd.read_csv(P/'windows.csv')
W['source'] = W.session.map(S.set_index('session').source)
W['eu_per_s'] = W.energy_eu/W.seconds
W['amp_spread_uV'] = W.amp_p90_uV-W.amp_p10_uV
W['Status'] = W['flags']
W['window_id'] = W.index


def batches():
    for s in S.itertuples():
        cols = C['event']+['SetID','source','Status','time_s','threshold_uV','strength_nVs']
        for b in pd.read_csv(OUT/(s.source+'.csv.gz'),usecols=cols,chunksize=50000):
            b = b[b.SetID.between(s.resume_id,s.suspend_id)].copy()
            if b.empty:
                continue
            w = W[W.session==s.session]
            b['session'] = s.session
            b['window_id'] = np.minimum(((b.time_s-s.start_s)//600).astype(int),len(w)-1)+w.index[0]
            yield b


def sample():
    rng = np.random.default_rng(SEED)
    parts = []
    for b in batches():
        b['priority'] = rng.random(len(b))
        parts.append(b.nsmallest(C['cap'],'priority'))
    return pd.concat(parts).sort_values('priority').groupby('session').head(C['cap']).reset_index(drop=True)


def monitor(model):
    parts,review = [],[]
    for b in batches():
        z = np.log1p(b[C['event']].to_numpy())
        x = model['scale'].transform(z)
        b['signature'] = model['labels'][model['centers'].predict(x)]
        b['forest'] = -model['forest'].score_samples(x)
        b['robust'] = (abs(z-model['median'])/model['mad']).max(axis=1)
        g = b.groupby('window_id')
        parts.append(g[['forest','robust']].sum().join(pd.crosstab(b.window_id,b.signature)))
        review.extend([b.nlargest(50,'forest'),b.nlargest(50,'robust'),b[b.Status!=0]])
    r = pd.concat(review).drop_duplicates(['source','SetID'])
    r.to_csv(D/'review.csv',index=False)
    counts = pd.concat(parts).groupby(level=0).sum().reindex(W.index,fill_value=0)
    np.testing.assert_array_equal(counts[list(range(K))].sum(axis=1),W.hits)
    w = W.join(counts.div(W.hits.replace(0,np.nan),axis=0).rename(columns=dict(enumerate('ABC'))))
    # Equal weight for occurrence and instrument energy flux. Fixed reference from active bins.
    rates = w[['hits_per_s','eu_per_s']]
    ref = rates[w.hits>0].median()
    idx = np.log2(1+rates/ref)
    for weight,name in [(.5,'AAI'),(.25,'energy_heavy'),(.75,'rate_heavy')]:
        w[name] = weight*idx.hits_per_s+(1-weight)*idx.eu_per_s
    for _,g in w.groupby('session'):
        a = g.AAI
        w.loc[g.index,'rolling'] = a.rolling(5,min_periods=1).median()
        diff = a[::-1].rolling(3).median()[::-1]-a.shift().rolling(3).median()
        w.loc[g.index,'shift'] = diff
    cutoff = max(1.,w['shift'].abs().quantile(.975))
    w['change'] = w['shift'].abs().ge(cutoff)
    w.to_csv(D/'monitor.csv',index=False)
    return dict(ref=ref.to_dict(),cutoff=cutoff)


def run():
    D.mkdir(parents=True,exist_ok=True)
    if inventory()!=json.loads((REPORT/'inventory.json').read_text()):
        raise ValueError('Raw baseline mismatch')
    with threadpool_limits(1):
        a = sample()
        print('event',len(a),flush=True)
        model = evaluate(a,'event')
        print('window',flush=True)
        evaluate(W[W.hits>0].copy(),'window')
        print('scoring',flush=True)
        info = monitor(model)
        from umap import UMAP
        for level in ('event','window'):
            t = pd.read_csv(D/f'{level}_sample.csv')
            z = np.log1p(t[C[level]])
            xy = UMAP(n_neighbors=C['neighbors'],random_state=SEED,n_jobs=1).fit_transform((z-z.mean())/z.std(ddof=0))
            np.savetxt(D/f'{level}_umap.csv',xy,delimiter=',')
        from .phase3_figures import draw
        draw()
    info.update(seconds=time.perf_counter()-START,peak_MiB=psutil.Process().memory_info().peak_wset/2**20)
    (D/'run.json').write_text(json.dumps(info,indent=2))
    print(info)
    hashes = {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(D.iterdir())
              if p.suffix in ['.csv','.png','.svg','.joblib']}
    (D/'manifest.json').write_text(json.dumps(hashes,indent=2))


if __name__=='__main__':
    run()
