"""Run the original analyses in a separate output directory. No baseline writes."""
import json
import hashlib
from . import data_loader as data
from . import phase2, phase2_figures, signatures, phase3, phase3_figures, phase3_context, phase3_audit

def main():
    tmp = data.ROOT/'.cache'/'audit-replay'
    tmp.mkdir(parents=True,exist_ok=True)
    a = data.REPORT/'phase2'
    b = signatures.D
    phase2.DEST = tmp/'phase2'
    phase2_figures.REPORT = tmp
    phase2.run()
    for m in [signatures,phase3,phase3_figures,phase3_context,phase3_audit]:
        m.D = tmp/'phase3'/'v1'
    phase3.run()
    phase3_context.run()
    phase3_audit.run()
    items = {}
    for original,new in [(a,phase2.DEST),(b,phase3.D)]:
        for name in json.loads((original/'manifest.json').read_text()):
            items[str((original/name).relative_to(data.REPORT))] = (original/name).read_bytes()==(new/name).read_bytes()
    for name in ('population.csv','context.csv'):
        items[name] = (b.parent/name).read_bytes()==(phase3.D.parent/name).read_bytes()
    (tmp/'matches.json').write_text(json.dumps(items,indent=2))
    print(len(items),[k for k,v in items.items() if not v])

if __name__=='__main__':
    main()
