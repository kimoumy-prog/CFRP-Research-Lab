"""Offline artifact gate. No uploads. Run after the demo build."""
import hashlib
import json
import re
import zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parent
SITE=ROOT/'web/pages'
DATA=SITE/'data'
forbidden=re.compile(rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|(?:AKIA|ASIA)[A-Z0-9]{16}|gh[pousr]_[A-Za-z0-9]{35,}|github_pat_[A-Za-z0-9_]{60,}|sk-[a-zA-Z0-9_-]{40,}|[A-Z]:[\\/]+Users[\\/]+',re.I)


def run():
    summary=json.loads((DATA/'summary.json').read_text())
    allowed={'index.html','.nojekyll','CITATION.cff','LICENSE','DATA_LICENSE.md','THIRD_PARTY_NOTICES.md',
             'data/events.csv','data/map.json','data/summary.json','data/sample.json',
             'data/models/event.json','data/models/window.json'}
    allowed.update('data/monitor/S%02d.json'%i for i in range(1,20))
    for name in summary['files']:
        if not (re.fullmatch(r'[A-Z0-9_]+\.md',name) or
                re.fullmatch(r'phase(?:2|3/v1)/[a-z_]+\.(?:svg|png)',name) or
                name in ('phase2/sessions.csv','phase2/statistics.csv','phase3/population.csv',
                         'phase3/v1/monitor.csv','phase3/v1/event_variance.csv')):
            raise ValueError(name)
        allowed.add('data/file/'+name)
    assert len(json.loads((DATA/'sample.json').read_text()))==6104
    assert len(json.loads((DATA/'map.json').read_text()))==6104
    assert len((DATA/'events.csv').read_text().splitlines())==6105
    assert sum(len(json.loads(p.read_text())) for p in (DATA/'monitor').glob('*.json'))==5147
    hashes={}
    guide='CFRP_Research_Lab_Maitrise_Scientifique'
    copies=list(SITE.glob('assets/'+guide+'-*.pdf'))
    assert len(copies)==1 and copies[0].read_bytes()==(ROOT/'docs'/(guide+'.pdf')).read_bytes()
    allowed.add(copies[0].relative_to(SITE).as_posix())
    for p in sorted(SITE.rglob('*')):
        if p.is_symlink():raise ValueError(p)
        if not p.is_file():continue
        name=p.relative_to(SITE).as_posix()
        if name not in allowed and not re.fullmatch(r'assets/[\w-]+\.(js|css|woff2?)',name):
            raise ValueError(name)
        content=p.read_bytes()
        if forbidden.search(content):raise ValueError('Possible secret or local path in '+name)
        hashes[name]=hashlib.sha256(content).hexdigest()
    assert not allowed-set(hashes)
    for path in ['src','web','tests','docs','.github','reports','.']:
        for f in (ROOT/path).glob('**/*' if path not in ('.','web') else '*'):
            if f.is_file() and f.suffix in ['.md','.txt','.py','.ts','.tsx','.yml','.cmd','.cff','.css','.json','.csv']:
                if forbidden.search(f.read_bytes()):raise ValueError('Review '+str(f))
    dest=ROOT/'release'
    dest.mkdir(exist_ok=True)
    archive=dest/'cfrp-pages-v1.1.0.zip'
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
        for name in hashes:
            info=zipfile.ZipInfo(name,(2026,12,27,0,0,0))
            info.create_system=3
            info.external_attr=0o100644<<16
            z.writestr(info,(SITE/name).read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(archive) as z:assert z.testzip() is None
    (dest/'SHA256.json').write_text(json.dumps(dict(files=hashes,archive=hashlib.sha256(archive.read_bytes()).hexdigest()),indent=2))
    print(len(hashes),archive.stat().st_size)


if __name__=='__main__':run()
