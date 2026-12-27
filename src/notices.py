"""Inventory installed packages without importing third-party code."""
from pathlib import Path
import json
from importlib.metadata import distributions
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
web=ROOT/'web'
def run():
    packages=json.loads((web/'package-lock.json').read_text())['packages']
    lines=['# Third-party notices','',
      'Original CFRP Research Lab code is Apache-2.0. Components retain their own licenses. '
      'The original SVG mark and procedural meshes use no imported aircraft assets. '
      'Manrope and IBM Plex Mono are bundled via Fontsource. Lucide supplies interface icons. '
      'See DATA_LICENSE.md for academic sources. This inventory includes tooling and platform-specific dependencies.','',
      '## npm lockfile','','Package | Version | Declared license','---|---|---']
    texts={}
    for key,meta in sorted(packages.items()):
        if not key:continue
        name=key.split('node_modules/')[-1]
        lines.append(f"{name} | {meta['version']} | {meta.get('license','Review upstream')}")
        path=web/key
        if not path.is_dir():continue
        for f in list(path.iterdir())+list((path/'licenses').glob('*')):
            if f.is_file() and f.name.lower().startswith(('license','licence','notice','copying','ofl')):
                text=f.read_text(encoding='utf8',errors='replace').strip()
                texts.setdefault(text,[]).append(name+' / '+f.name)
    lines+=['','## Python environment','','Installed separately, excluded from the static site runtime.','',
            'Package | Version | License metadata','---|---|---']
    for d in sorted(distributions(),key=lambda a:a.name.lower()):
        m=d.metadata
        license=m.get('License-Expression') or m.get('License') or ', '.join(k.split(' :: ')[-1] for k in m.get_all('Classifier',[]) if k.startswith('License ::')) or 'Review upstream'
        lines.append(f'{d.name} | {d.version} | {license.splitlines()[0][:100]}')
    for content,pkgs in texts.items():
        lines+=['','## '+', '.join(pkgs),'','~~~~text',content,'~~~~']
    (ROOT/'THIRD_PARTY_NOTICES.md').write_text('\n'.join(lines),encoding='utf8')
    print(len(packages)-1,len(texts),Counter(m.get('license') for m in packages.values()))
if __name__=='__main__':run()
