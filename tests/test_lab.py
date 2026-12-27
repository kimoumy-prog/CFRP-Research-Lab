import json
import pandas as pd
import pytest
from fastapi.testclient import TestClient
from src.lab_api import app, REPORT, D, SESSIONS

client = TestClient(app)


def get(path):
    response = client.get('/api/'+path)
    assert response.status_code==200, response.text[:100]
    return response.json()


def test_summary():
    d = get('summary')
    assert d['hits']==sum(d['groups'])==1084751
    assert d['sources']==17 and len(d['sessions'])==19
    assert d['active']==1485 and d['windows']==5147
    assert (d['flagged'],d['votes'])==(51,52)
    assert sum(d['variance'])==pytest.approx(1)


def test_hit_filter_and_page():
    x = get('events/S10')
    y = get('events/S10?page=1')
    assert x['total']==641799 and len(x['rows'])==30
    assert sum(b[2] for b in x['hist'])==x['total']
    assert x['rows'][-1]['SetID']<y['rows'][0]['SetID']
    a = get('events/S17?status=273&minimum=10000&order=energy_eu')
    assert a['rows'][0]['SetID']==204180
    assert all(r['Status']==273 and r['energy_eu']>=10000 for r in a['rows'])
    assert get('hit/S17/204180')['event']==a['rows'][0]
    assert client.get('/api/hit/S16/204180').status_code==404
    assert 'SetID' in client.get('/api/events/S16?export=true').text.splitlines()[0]


@pytest.mark.parametrize('path',['monitor/S00','events/S20','events/S10?page=-1',
                                'file/inventory.sqlite','events/S10?feature=SetID','models/xyz'])
def test_reject(path):
    assert client.get('/api/'+path).status_code in [404,422]


def test_projection_models():
    pts = get('map')
    assert len(pts)==6104
    p = pts[0]
    sample = get(f"hit/{p['session']}/{p['SetID']}")['sample'][0]
    assert sample['signature']==p['signature']
    assert sample['PC1']==pytest.approx(p['PC1'])
    assert get('review?flagged=true')['total']==51
    for level in ['event','window']:
        models = get('models/'+level)
        assert len(models['folds'])==36
        assert len(models['models'])==len(pd.read_csv(D/f'{level}_models.csv'))


def test_boundaries():
    for s in SESSIONS.itertuples():
        bins = get('monitor/'+s.session)
        assert bins[0]['start_s']==pytest.approx(s.start_s)
        assert bins[-1]['end_s']==pytest.approx(s.end_s)
        assert all(b['session']==s.session for b in bins)
        assert bins[-1]['cum_hits']==s.hits
        assert bins[-1]['cum_eu']==pytest.approx(s.energy_eu)
        assert sum(b['hits'] for b in bins)==s.hits
