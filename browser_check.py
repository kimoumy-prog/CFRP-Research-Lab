"""Exercise the production UI in headless Edge against a temporary local server."""
import threading
import time
import sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parent
PUBLIC = '--public' in sys.argv
STATIC = PUBLIC or '--static' in sys.argv
FIREFOX = '--firefox' in sys.argv
OUT = ROOT/'docs'/('public-screenshots' if PUBLIC else 'static-screenshots' if STATIC else 'screenshots')
OUT.mkdir(parents=True,exist_ok=True)
names = ['overview','composite','rig','events','signatures','review','replay','validation','library']


def run(p):
    browser = p.firefox.launch() if FIREFOX else p.chromium.launch(channel='msedge',headless=True,args=['--enable-unsafe-swiftshader','--use-angle=swiftshader','--no-first-run'])
    page = browser.new_page(viewport={'width':1440,'height':960})
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_default_timeout(60000)
    page.on('response',lambda r:errors.append(r.url) if r.status>=400 or (STATIC and '/api/' in r.url) else None)
    if FIREFOX:
        page.add_init_script("localStorage.graphics='2D'")
    page.goto('https://kimoumy-prog.github.io/CFRP-Research-Lab/' if PUBLIC else
              'http://127.0.0.1:8743/pages/' if STATIC else 'http://127.0.0.1:8742/')
    assert page.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--a').trim()") == '#f0a572'
    if FIREFOX:
        page.locator('.kpis').wait_for()
        for i in range(9):
            page.locator('nav button').nth(i).click()
            page.wait_for_timeout(750)
            assert not page.get_by_text('View unavailable.',exact=False).count()
        page.locator('.markdown h1').first.wait_for()
        assert not errors,errors
        print('PASS Firefox 2D',browser.version)
        browser.close()
        return
    def snap(key):
        page.wait_for_timeout(750)
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),key
        assert not page.get_by_text('View unavailable.',exact=False).count()
        page.screenshot(path=OUT/(key+'.png'),animations='allow' if key=='intro' else 'disabled',timeout=45000)
        print(key,flush=True)
    page.locator('.intro canvas').first.wait_for()
    page.locator('.intro[data-shot=air]').wait_for()
    snap('intro')
    page.evaluate("document.querySelector('.intro button')?.click()")
    page.locator('.art').wait_for()
    assert page.locator('.art .dial').count()==1
    assert 'GRAPHITE' in page.locator('.version').text_content()
    if STATIC:
        page.get_by_text('Precomputed demonstration',exact=False).first.wait_for()
    for i,name in enumerate(names):
        page.locator('nav button').nth(i).click()
        page.locator(['.kpis','.stage canvas','.stage canvas','table button','.band','table button','input[type=range]','table','.markdown h1'][i]).first.wait_for()
        if i==1:
            page.get_by_label('Learning topic').select_option('7')
        if i==4:
            page.get_by_role('button',name='UMAP').click()
        snap(name)
        if name=='library':
            link=page.locator('a[download$=".pdf"]')
            assert link.get_attribute('href')==page.locator('a[lang="fr"][target="_blank"]').get_attribute('href')
            with page.expect_download() as pending:
                link.click()
            pdf=pending.value
            assert pdf.suggested_filename=='CFRP_Research_Lab_Maitrise_Scientifique.pdf'
            assert pdf.path().read_bytes()==(ROOT/'docs'/pdf.suggested_filename).read_bytes()
        if i==0:
            for preset in ['Performance','Cinematic','2D','Balanced']:
                page.get_by_label('Graphics').select_option(preset)
                page.locator('.art '+('svg.flat' if preset=='2D' else 'canvas')).first.wait_for()
        if i==3:
            page.get_by_label('Next page').click()
            page.get_by_text('Page 2 /',exact=False).first.wait_for()
            page.get_by_label('Status',exact=True).select_option('0')
            with page.expect_download() as dl:
                page.locator('a[download]').first.click()
            assert 'SetID' in dl.value.path().open(encoding='utf8').readline()
            page.locator('table button').first.click()
            page.get_by_role('dialog').get_by_text('channel',exact=True).wait_for()
            snap('inspection')
            page.keyboard.press('Escape')
        if i==6:
            page.get_by_role('button',name='Play',exact=True).click()
            page.get_by_role('button',name='Pause',exact=True).click()
            page.get_by_label('Acquisition interval').select_option('S16')
            page.get_by_text('Bin 1 / 1',exact=True).wait_for()
    page.get_by_role('button',name='Presentation',exact=True).click()
    page.get_by_label('Pause presentation').click()
    page.get_by_label('Next chapter').click()
    snap('presentation')
    page.keyboard.press('ArrowRight')
    page.get_by_text('Laboratory setup',exact=False).first.wait_for()
    page.keyboard.press('ArrowLeft')
    page.keyboard.press('Space')
    page.keyboard.press('Space')
    page.get_by_label('Fullscreen').click()
    page.wait_for_function('document.fullscreenElement !== null')
    page.get_by_label('Fullscreen').click()
    page.get_by_label('End presentation').click()
    page.emulate_media(reduced_motion='reduce')
    page.set_viewport_size({'width':390,'height':844})
    page.reload()
    page.locator('.kpis').wait_for()
    assert not page.locator('.intro').count()
    snap('mobile')
    for i in range(1,9):
        page.get_by_label('Navigation',exact=True).click()
        page.locator('nav button').nth(i).click()
        page.wait_for_timeout(500)
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),i
    assert not errors,errors
    print('PASS',browser.version)
    browser.close()


if __name__=='__main__':
    if PUBLIC:
        with sync_playwright() as p:
            run(p)
        sys.exit()
    if STATIC:
        class Handler(SimpleHTTPRequestHandler):
            def log_message(self,*args): pass
            def translate_path(self,path):
                path=super().translate_path(path)
                return path if Path(path).resolve().is_relative_to((ROOT/'web/pages').resolve()) else str(ROOT/'web/pages/absent')
        with ThreadingHTTPServer(('127.0.0.1',8743),partial(Handler,directory=ROOT/'web')) as static:
            threading.Thread(target=static.serve_forever,daemon=True).start()
            try:
                with sync_playwright() as p:
                    run(p)
            finally:
                static.shutdown()
        sys.exit()
    import uvicorn
    from src.lab_api import app
    server=uvicorn.Server(uvicorn.Config(app,host='127.0.0.1',port=8742,log_level='warning'))
    t=threading.Thread(target=server.run,daemon=True)
    t.start()
    try:
        for _ in range(100):
            if server.started:
                break
            time.sleep(.1)
        assert server.started
        with sync_playwright() as p:
            run(p)
    finally:
        server.should_exit=True
        t.join(5)
