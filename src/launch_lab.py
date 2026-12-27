"""Single-user Windows entry point. Bind only to loopback."""
import threading
import time
import webbrowser
from urllib.request import urlopen
import uvicorn
from .lab_api import app, ROOT

URL = 'http://127.0.0.1:8741/'


def ready():
    try:
        with urlopen(URL+'api/summary',timeout=2) as r:
            return b'"sessions"' in r.read(80)
    except OSError:
        return False


def browse():
    for _ in range(60):
        if ready():
            webbrowser.open(URL)
            return
        time.sleep(.5)


if __name__=='__main__':
    if not (ROOT/'web/dist/index.html').exists():
        raise SystemExit('Missing production build. Follow README.md.')
    if ready():
        webbrowser.open(URL)
    else:
        threading.Thread(target=browse,daemon=True).start()
        uvicorn.run(app,host='127.0.0.1',port=8741,access_log=False,limit_concurrency=32)
