"""Verify the v1 Zenodo RAR against its public digest, inventory and local raw files."""
import hashlib
import json
import subprocess
from .data_loader import REPORT, ROOT, inventory


def verify():
    archive = ROOT/'.cache/AE_R05_proportional.rar'
    expected = json.loads((REPORT/'inventory.json').read_text())
    if inventory()!=expected:
        raise ValueError('Raw inventory changed')
    with archive.open('rb') as stream:
        md5 = hashlib.file_digest(stream,'md5').hexdigest()
    if md5!='b7746a09435b3f4c4fcae285a5366563':
        raise ValueError('Zenodo v1 MD5 mismatch')
    with archive.open('rb') as stream:
        sha = hashlib.file_digest(stream,'sha256').hexdigest()
    names=subprocess.check_output(['tar.exe','-tf',archive],text=True).splitlines()
    if sorted(names)!=sorted(expected):
        raise ValueError('Archive membership mismatch')
    with subprocess.Popen(['tar.exe','-xOf',archive],stdout=subprocess.PIPE) as process:
        for name in names:
            left=expected[name]['bytes']
            h=hashlib.sha256()
            while left:
                chunk=process.stdout.read(min(left,1024*1024))
                if not chunk:
                    raise ValueError('Unexpected EOF '+name)
                h.update(chunk)
                left-=len(chunk)
            if h.hexdigest()!=expected[name]['sha256']:
                process.kill()
                raise ValueError('SHA-256 mismatch '+name)
            print('Matched',name,flush=True)
        if process.stdout.read(1) or process.wait()!=0:
            raise ValueError('Unexpected trailing data or archive reader failure')
    print('PASS',len(names),md5,sha)


if __name__=='__main__':
    verify()
