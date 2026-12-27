"""Build an allowlisted source ZIP with an approved static snapshot, no Git operations."""
import json
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
from hashlib import sha256
from verify_public import ROOT, SITE, forbidden, run

def archive():
    run()
    paths={}
    guide='docs/CFRP_Research_Lab_Maitrise_Scientifique.pdf'
    paths[guide]=ROOT/guide
    for pat in ['*.md','LICENSE','CITATION.cff','.gitignore','requirements*.txt','phase3.json',
                'Launch-CFRP-Lab.cmd','browser_check.py','verify_public.py','package_source.py',
                '.github/workflows/verify.yml','src/*.py','tests/*.py','docs/*.md',
                'docs/screenshots/*.png','docs/static-screenshots/*.png','docs/public-screenshots/*.png','reports/*.md','reports/inventory.json',
                'web/*.ts','web/*.tsx','web/*.css','web/index.html','web/package.json',
                'web/package-lock.json','web/tsconfig.json']:
        for f in ROOT.glob(pat):
            paths[f.relative_to(ROOT).as_posix()]=f
    for f in SITE.rglob('*'):
        rel=f.relative_to(SITE)
        if f.is_file() and rel.parts[0] not in ('assets','index.html'):
            paths['public-snapshot/'+rel.as_posix()]=f
    dest=ROOT/'release'
    output=dest/'cfrp-source-v1.1.0.zip'
    entries={}
    with ZipFile(output,'w') as z:
        for name,f in sorted(paths.items()):
            if not f.resolve().is_relative_to(ROOT) or f.is_symlink() or f.stat().st_size>10_000_000:
                raise ValueError(name)
            data=f.read_bytes()
            if forbidden.search(data):raise ValueError('Review '+name)
            item=ZipInfo(name,(2026,12,27,0,0,0))
            item.create_system=3
            item.external_attr=0o100644<<16
            z.writestr(item,data,compress_type=ZIP_DEFLATED)
            entries[name]=sha256(data).hexdigest()
    with ZipFile(output) as z:
        assert z.testzip() is None
    (dest/'source-SHA256.json').write_text(json.dumps(dict(files=entries,archive=sha256(output.read_bytes()).hexdigest()),indent=2))
    print(len(paths),max((p.stat().st_size,k) for k,p in paths.items()),output.stat().st_size)


if __name__=='__main__':
    archive()
