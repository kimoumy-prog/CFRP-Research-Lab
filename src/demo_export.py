"""Generate only approved, precomputed public subsets for the offline Pages build."""
from pathlib import Path
import json
import shutil
from .lab_api import ROOT, REPORT, files, summary, projection, models, monitor, table, rec

DEST = ROOT/'web/demo-data/data'
DOCS = {'ACOUSTIC_ACTIVITY_INDEX','ANOMALY_ANALYSIS','CLUSTER_INTERPRETATION',
        'DATA_LIMITATIONS','EXPERIMENTAL_PROTOCOL','FEATURE_DICTIONARY','MODEL_COMPARISON',
        'ROBUSTNESS_VALIDATION','SCIENTIFIC_FOUNDATIONS','ML_FEASIBILITY'}
TABLES = {'phase2/sessions.csv','phase2/statistics.csv','phase3/population.csv',
          'phase3/v1/monitor.csv','phase3/v1/event_variance.csv'}

def put(name,data):
    p=DEST/(name+'.json')
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(data,allow_nan=False,separators=(',',':')),encoding='utf8')


def export():
    DEST.mkdir(exist_ok=True,parents=True)
    s=summary().copy()
    allowed = []
    for key,p in files.items():
        if key in TABLES or key in {v+'.md' for v in DOCS} or (
            p.suffix in ('.png','.svg') and p.parent in [REPORT/'phase2',REPORT/'phase3/v1']
            and p.name in json.loads((p.parent/'manifest.json').read_text())):
            out=DEST/'file'/key
            out.parent.mkdir(exist_ok=True,parents=True)
            shutil.copyfile(p,out)
            allowed.append(key)
    s['files']=sorted(allowed)
    put('summary',s)
    put('map',projection())
    for level in ['event','window']:
        put('models/'+level,models(level))
    for item in s['sessions']:
        sid=item['session']
        put('monitor/'+sid,monitor(sid))
    a=table('event_sample').drop(columns='priority').assign(channel=1)
    assert len(a)==6104 and a.groupby('session').size().max()==400
    put('sample',rec(a))
    a.to_csv(DEST/'events.csv',index=False)
    for name in ['LICENSE','DATA_LICENSE.md','THIRD_PARTY_NOTICES.md','CITATION.cff']:
        shutil.copyfile(ROOT/name,DEST.parent/name)
    (DEST.parent/'.nojekyll').touch()


if __name__=='__main__':
    export()
