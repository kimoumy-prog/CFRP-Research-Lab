"""Retrospective analysis. Metadata are used for audit and sampling only."""
import json
import joblib
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans, MiniBatchKMeans, HDBSCAN
from sklearn.mixture import GaussianMixture
from sklearn.preprocessing import StandardScaler, RobustScaler
from sklearn.decomposition import PCA, IncrementalPCA
from sklearn.neighbors import LocalOutlierFactor
from sklearn.ensemble import IsolationForest
from sklearn import metrics as M
from .data_loader import ROOT, REPORT

C = json.loads((ROOT/'phase3.json').read_text())
D = REPORT/'phase3'/C['version']
SEED = C['seeds'][0]
K = C['k']


def cluster(method, seed, k):
    if method == 'GMM':
        return GaussianMixture(k,random_state=seed,n_init=2)
    if method == 'HDBSCAN':
        return HDBSCAN(min_cluster_size=25, min_samples=8)
    cls = KMeans if method=='KMeans' else MiniBatchKMeans
    return cls(k,n_init=5,random_state=seed)


def quality(x,y):
    keep = y>=0
    a,b = x[keep],y[keep]
    out = dict(groups=len(np.unique(b)),coverage=keep.mean())
    if 1 < out['groups'] < len(a):
        out.update(silhouette=M.silhouette_score(a,b,sample_size=min(1200,len(a)),random_state=SEED),
                   DB=M.davies_bouldin_score(a,b),CH=M.calinski_harabasz_score(a,b))
    return out


def evaluate(frame,level):
    cols = C[level]
    raw = frame[cols].to_numpy(float)
    if not np.isfinite(raw).all() or raw.min()<0:
        raise ValueError('Invalid descriptors')
    log = np.log1p(raw)
    scale = StandardScaler().fit(log)
    x = scale.transform(log)
    pca = PCA().fit(x)
    inc = IncrementalPCA(n_components=len(cols),batch_size=256).fit(x)
    pd.DataFrame(dict(pca=pca.explained_variance_ratio_,incremental=inc.explained_variance_ratio_)).to_csv(D/f'{level}_variance.csv',index=False)
    pd.DataFrame(pca.components_.T,index=cols).to_csv(D/f'{level}_axes.csv')
    result = frame.copy()
    result[['PC1','PC2']] = pca.transform(x)[:,:2]
    base = cluster('KMeans',SEED,K).fit(x)
    labels = np.argsort(np.argsort(base.cluster_centers_[:,cols.index('energy_eu' if level=='event' else 'eu_per_s')]))
    result['signature'] = labels[base.labels_]
    rows = []
    for method in ['KMeans','MiniBatch','GMM','HDBSCAN']:
        for k in ([None] if method=='HDBSCAN' else [2,3,4]):
            for seed in (C['seeds'][:1] if k is None else C['seeds']):
                model = cluster(method,seed,k)
                y = model.fit_predict(x)
                if seed==SEED:
                    ref = y
                row = dict(method=method,k=k,seed=seed,ARI=M.adjusted_rand_score(ref,y),**quality(x,y))
                if method=='GMM':
                    row.update(AIC=model.aic(x),BIC=model.bic(x),uncertainty=(1-model.predict_proba(x).max(1)).mean())
                    if k==K and seed==SEED:
                        result['gmm_uncertainty'] = 1-model.predict_proba(x).max(1)
                if method=='HDBSCAN':
                    result['density_group'] = y
                rows.append(row)
    pd.DataFrame(rows).to_csv(D/f'{level}_models.csv',index=False)
    sensitivity = []
    zero = frame.Status.eq(0).to_numpy()
    for key,z,fit,sc in [('standard',log,None,StandardScaler()),('robust',log,None,RobustScaler()),
                         ('linear',raw,None,StandardScaler()),('reduced',np.delete(log,cols.index('energy_eu' if level=='event' else 'eu_per_s'),1),None,StandardScaler()),
                         ('status_zero',log,zero,StandardScaler()),
                         ('below_p999',log,raw[:,4 if level=='event' else 1]<np.quantile(raw[:,4 if level=='event' else 1],.999),StandardScaler())]:
        fit = np.ones(len(x),bool) if fit is None else fit
        z = sc.fit(z[fit]).transform(z)
        y = cluster('KMeans',SEED,K).fit(z[fit]).predict(z)
        sensitivity.append(dict(case=key,n=fit.sum(),ARI=M.adjusted_rand_score(base.labels_,y),**quality(z,y)))
    pd.DataFrame(sensitivity).to_csv(D/f'{level}_sensitivity.csv',index=False)
    folds = []
    for key in ['session','source']:
        for group in frame[key].unique():
            hold = frame[key].eq(group).to_numpy()
            tr = ~hold
            sc = StandardScaler().fit(log[tr])
            z = sc.transform(log)
            km = cluster('KMeans',SEED,K).fit(z[tr])
            d = km.transform(z).min(axis=1)
            y = km.predict(z[hold])
            folds.append(dict(grouping=key,held=group,n=hold.sum(),train=d[tr].mean(),test=d[hold].mean(),
                agreement=M.adjusted_rand_score(y,base.labels_[hold]) if len(y)>=30 else np.nan,
                **quality(z[hold],y)))
    pd.DataFrame(folds).to_csv(D/f'{level}_folds.csv',index=False)
    iso = IsolationForest(n_estimators=C['trees'],random_state=SEED).fit(x)
    median = np.median(log,axis=0)
    mad = 1.4826*np.median(abs(log-median),axis=0)
    if np.any(mad==0):
        raise ValueError('Degenerate scale')
    result['forest'] = -iso.score_samples(x)
    result['robust'] = (abs(log-median)/mad).max(axis=1)
    lof = LocalOutlierFactor(n_neighbors=25).fit(x)
    result['lof'] = -lof.negative_outlier_factor_
    votes = result[['forest','robust','lof']]
    result['votes'] = votes.ge(votes.quantile(C['tail'])).sum(axis=1)
    artifact = dict(config=C,columns=cols,scale=scale,pca=pca,incremental=inc,centers=base,
                    labels=labels,forest=iso,median=median,mad=mad)
    joblib.dump(artifact,D/f'{level}.joblib',compress=3)
    result.to_csv(D/f'{level}_sample.csv',index=False)
    return artifact
