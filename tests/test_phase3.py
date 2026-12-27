import json
import hashlib
import numpy as np
import pandas as pd
import pytest
import joblib
from src.signatures import D,C,SEED
from src.data_loader import REPORT

def read(key):
    return pd.read_csv(D/(key+'.csv'))


@pytest.mark.parametrize('level',['event','window'])
def test_design(level):
    f = read(level+'_sample')
    assert set(C[level]).isdisjoint({'SetID','session','source','Status','time_s','threshold_uV','channel'})
    assert np.isfinite(f[C[level]]).all().all()
    if level=='event':
        assert f.groupby('session').size().max()==C['cap']
        assert not f.duplicated(['SetID','source']).any()
        assert len(f)==6104
    else:
        assert len(f)==1485 and f.hits.gt(0).all()
    assert f.gmm_uncertainty.between(0,1).all()
    assert np.loadtxt(D/f'{level}_umap.csv',delimiter=',').shape==(len(f),2)
    v = read(level+'_variance')
    np.testing.assert_allclose(v.pca,v.incremental,atol=1e-8)
    assert v.pca.sum()==pytest.approx(1)
    a = joblib.load(D/f'{level}.joblib')
    x = a['scale'].transform(np.log1p(f[C[level]].values))
    np.testing.assert_array_equal(a['labels'][a['centers'].predict(x)],f.signature)
    np.testing.assert_allclose(-a['forest'].score_samples(x),f.forest,atol=.01)


@pytest.mark.parametrize('level',['event','window'])
def test_groups(level):
    f = read(level+'_sample')
    folds = read(level+'_folds')
    for name,n in [('session',19),('source',17)]:
        g = folds[folds.grouping==name]
        assert len(g)==n
        assert g.set_index('held').n.to_dict()==f.groupby(name).size().to_dict()
    m = read(level+'_models')
    assert set(m.method)=={'KMeans','MiniBatch','GMM','HDBSCAN'}
    assert m[m.method=='GMM'].BIC.notna().all()
    assert m.coverage.between(0,1).all()
    assert set(m.seed)==set(C['seeds'])


def test_monitor():
    w = read('monitor')
    assert len(w)==5147 and w.hits.sum()==1084751
    np.testing.assert_allclose(w.loc[w.hits>0,list('ABC')].sum(axis=1),1)
    assert w.loc[w.hits==0,list('ABC')+['forest']].isna().all().all()
    assert w.loc[w.hits==0,'AAI'].eq(0).all()
    assert w.groupby('session').head(3)['shift'].isna().all()
    assert w.groupby('session').tail(2)['shift'].isna().all()
    assert read('review').Status.ne(0).sum()==316
    assert np.isfinite(w.AAI).all()
    assert np.allclose(w.AAI,(w.energy_heavy+w.rate_heavy)/2)
    pop = pd.read_csv(D.parent/'population.csv')
    assert pop.n.sum()==1084751
    np.testing.assert_allclose(pop.groupby('signature').n.sum(),w[list('ABC')].mul(w.hits,axis=0).sum())


def test_replay():
    manifest = json.loads((D/'manifest.json').read_text())
    for name,h in manifest.items():
        assert hashlib.sha256((D/name).read_bytes()).hexdigest()==h
    assert len(list(D.glob('*.png')))==len(list(D.glob('*.svg')))==13
