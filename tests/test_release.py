import json
import csv
import sqlite3
import pytest
from fastapi.testclient import TestClient
from src.lab_api import app, ROOT, INDEX, readonly

api=TestClient(app)


def test_read_only_policy():
    for method in ['POST','PUT','DELETE','PATCH']:
        assert api.request(method,'/api/summary').status_code==405
    with readonly(INDEX) as con:
        with pytest.raises(sqlite3.OperationalError,match='readonly'):
            con.execute('CREATE TABLE guard_test (a int)')
    assert api.get('/api/summary',headers={'Origin':'https://example.org'}).status_code==403
    assert api.get('/api/summary',headers={'Host':'example.org'}).status_code==400
    assert 'frame-ancestors' in api.get('/api/summary').headers['content-security-policy']


def test_bounds():
    for path in ['events/S01?status=999','hit/S10/999999999999999999999',
                 'events/S01?minimum=inf','events/S01?order=unknown']:
        assert api.get('/api/'+path).status_code==422
    assert api.get('/api/summary?x='+'x'*1025).status_code==414
    assert api.get('/api/file/phase3/v1/event.joblib').status_code==404


def test_demo_evidence():
    base=ROOT/'web/demo-data/data'
    if not base.exists():
        pytest.skip('Run python -m src.demo_export for demo verification')
    read=lambda name:json.loads((base/(name+'.json')).read_text())
    summary=read('summary')
    a=read('sample')
    assert len(a)==summary['sample']==6104
    assert sum(r['votes']>=2 for r in a)==52
    assert [(r['session'],r['SetID']) for r in a]==[(r['session'],r['SetID']) for r in read('map')]
    assert sum(read('monitor/'+s['session'])[-1]['cum_hits'] for s in summary['sessions'])==1084751
    assert all((base/'file'/x).is_file() for x in summary['files'])
    assert not any(f.suffix in ['.pridb','.sqlite','.joblib','.gz','.env'] for f in base.rglob('*'))
    with (base/'events.csv').open() as stream:
        assert len(list(csv.DictReader(stream)))==6104
