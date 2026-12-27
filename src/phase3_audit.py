"""Streaming population sensitivity and contextual associations."""
import numpy as np
import pandas as pd
import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import MiniBatchKMeans
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score
from threadpoolctl import threadpool_limits
from .phase3 import batches,C,D,SEED,K


def run():
    ref = joblib.load(D/'event.joblib')
    scalers = [StandardScaler(),StandardScaler()]
    models = [MiniBatchKMeans(K,random_state=SEED,n_init=1) for i in scalers]
    result = []
    for stage in range(3):
        for b in batches():
            z = np.log1p(b[C['event']].values)
            if stage==2:
                pred = [m.predict(s.transform(z)) for m,s in zip(models,scalers)]
                b['signature'] = ref['labels'][ref['centers'].predict(ref['scale'].transform(z))]
                b['all_mb'],b['zero_mb'] = pred
                result.append(b[['signature','all_mb','zero_mb','session','Status','threshold_uV']].groupby(
                    ['signature','all_mb','zero_mb','session','Status','threshold_uV']).size().rename('n').reset_index())
                continue
            for s,m,part in zip(scalers,models,[z,z[b.Status.eq(0)]]):
                if stage==0:
                    s.partial_fit(part)
                elif len(part)>=K or hasattr(m,'cluster_centers_'):
                    m.partial_fit(s.transform(part))
    cols = list(result[0].columns[:-1])
    g = pd.concat(result).groupby(cols).n.sum().reset_index()
    g.to_csv(D.parent/'population.csv',index=False)
    print('population ARI',adjusted_rand_score(np.repeat(g.all_mb.values,g.n),np.repeat(g.zero_mb.values,g.n)))
    print(g.groupby('signature').n.sum())
    for level in ['event','window']:
        f = pd.read_csv(D/f'{level}_sample.csv')
        print(level, 'votes', (f.votes>=2).sum(), 'flagged',((f.votes>=2)&(f.Status>0)).sum())
        print(f.groupby('signature')[C[level]].median().round(2).to_string())
        print('variance',pd.read_csv(D/f'{level}_variance.csv').pca.head(2).sum())
        folds = pd.read_csv(D/f'{level}_folds.csv')
        print(folds.groupby('grouping')[['train','test','agreement']].median())
        print(folds.groupby('grouping').test.quantile([.25,.75]))
        for k in ['session','Status','threshold_uV' if level=='event' else 'threshold_min_uV']:
            print(k,normalized_mutual_info_score(f.signature,f[k].astype(str)))
        print(f.groupby(f.votes>=2)[C[level]].median().to_string())
    w = pd.read_csv(D/'monitor.csv')
    print('change',w.change.sum(),w.groupby('change').forest.mean())
    print(w[['AAI','energy_heavy','rate_heavy','forest']].corr(method='spearman'))
    print(w[w.hits>0][['AAI','energy_heavy','rate_heavy','forest']].corr(method='spearman'))


if __name__=='__main__':
    with threadpool_limits(1):
        run()
