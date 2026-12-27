"""Local, read-only HTTP interface to the original analytical outputs."""
import csv
import io
import json
import sqlite3
from functools import lru_cache
from typing import Literal
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from starlette.middleware.trustedhost import TrustedHostMiddleware
from .lab_index import INDEX, SESSIONS, build
from .data_loader import REPORT, ROOT, readonly

D = REPORT/'phase3/v1'
app = FastAPI(docs_url=None,redoc_url=None,openapi_url=None)
app.add_middleware(TrustedHostMiddleware,allowed_hosts=['127.0.0.1','localhost','testserver'])
files = {p.relative_to(REPORT).as_posix():p for p in REPORT.rglob('*')
         if p.suffix in ('.md','.svg','.png','.csv','.json') and not p.is_symlink()
         and p.resolve().is_relative_to(REPORT.resolve())}
build()


@app.middleware('http')
async def local_only(request, call_next):
    from fastapi.responses import Response
    origin = request.headers.get('origin')
    if origin and origin != 'http://'+request.headers.get('host',''):
        return Response(status_code=403)
    if len(request.scope['query_string'])>1024 or len(request.url.path)>300:
        return Response(status_code=414)
    response = await call_next(request)
    response.headers['X-Content-Type-Options']='nosniff'
    response.headers['Referrer-Policy']='no-referrer'
    response.headers['Content-Security-Policy']=(
        "default-src 'self'; img-src 'self' data: blob:; style-src 'self' 'unsafe-inline'; "
        "object-src 'none'; frame-ancestors 'none'; base-uri 'none'")
    return response


def rec(f):
    return json.loads(f.to_json(orient='records',double_precision=15))


def check(s):
    if s not in SESSIONS.session.values:
        raise HTTPException(404,'Unknown acquisition')


@lru_cache
def table(name):
    return pd.read_csv(D/(name+'.csv'))


@app.get('/api/summary')
@lru_cache
def summary():
    w = table('monitor')
    p = pd.read_csv(D.parent/'population.csv')
    a = table('event_sample')
    unusual = a[a.votes>=2]
    return dict(sessions=rec(SESSIONS),hits=int(w.hits.sum()),sources=SESSIONS.source.nunique(),
        active=int((w.hits>0).sum()),windows=len(w),changes=int(w.change.sum()),
        groups=p.groupby('signature').n.sum().tolist(),sample=len(a),votes=len(unusual),
        flagged=int(unusual.Status.ne(0).sum()),status=sorted(p.Status.unique().tolist()),
        files=sorted(files),variance=table('event_variance').pca.tolist(),
        windowVariance=table('window_variance').pca.tolist(),
        profiles=rec(a.groupby('signature')[['amplitude_uV','duration_us','energy_eu','Counts']].median().reset_index()),
        run=json.loads((D/'run.json').read_text()))


@app.get('/api/file/{path:path}')
def file(path:str):
    if path not in files:
        raise HTTPException(404)
    return FileResponse(files[path])


@app.get('/api/monitor/{session}')
def monitor(session:str):
    check(session)
    w = table('monitor')
    return rec(w[w.session==session])


@app.get('/api/models/{level}')
def models(level:Literal['event','window']):
    return {k:rec(table(level+'_'+k)) for k in ('axes','models','folds','sensitivity')}


@app.get('/api/map')
@lru_cache
def projection():
    a = table('event_sample').copy()
    a[['U1','U2']] = np.loadtxt(D/'event_umap.csv',delimiter=',')
    return rec(a[['session','SetID','PC1','PC2','U1','U2','signature','gmm_uncertainty','Status']])


@app.get('/api/review')
def review(session:str='',method:Literal['votes','forest','lof','robust','energy_eu']='votes',
           flagged:bool=False):
    f = table('review' if method=='energy_eu' else 'event_sample')
    if session:
        check(session)
        f = f[f.session==session]
    if flagged:
        f = f[f.Status!=0]
    if method=='votes':
        f = f[f.votes>=2]
    return dict(total=len(f),rows=rec(f.nlargest(100,method)))


@app.get('/api/hit/{session}/{key}')
def hit(session:str,key:int):
    check(session)
    if not 0 < key < 2**63:
        raise HTTPException(422)
    with readonly(INDEX) as db:
        db.row_factory = sqlite3.Row
        row = db.execute('SELECT * FROM hits WHERE session=? AND SetID=?',(session,key)).fetchone()
    if not row:
        raise HTTPException(404)
    a = table('event_sample')
    return dict(event=dict(row),sample=rec(a[(a.session==session)&(a.SetID==key)]))


@app.get('/api/events/{session}')
def events(session:str,page:int=Query(0,ge=0,le=100000),status:int|None=None,
           feature:Literal['energy_eu','amplitude_uV','duration_us']='energy_eu',
           minimum:float=Query(0,ge=0,allow_inf_nan=False),export:bool=False,
           order:Literal['SetID','energy_eu']='SetID'):
    check(session)
    if status is not None and status not in summary()['status']:
        raise HTTPException(422,'Unknown status')
    args = [session,minimum]
    where = f' FROM hits WHERE session=? AND {feature}>=?'
    if status is not None:
        where += ' AND Status=?'
        args.append(status)
    index = 'energy' if order=='energy_eu' else ('code' if status is not None else 'hit')
    sql = 'SELECT *'+where.replace('FROM hits',f'FROM hits INDEXED BY {index}')+(
        ' ORDER BY SetID' if order=='SetID' else ' ORDER BY energy_eu DESC,SetID')
    if export:
        def stream():
            with readonly(INDEX) as db:
                c = db.execute(sql,args)
                buf = io.StringIO()
                writer = csv.writer(buf)
                writer.writerow([d[0] for d in c.description])
                while True:
                    batch = c.fetchmany(2000)
                    writer.writerows(batch)
                    yield buf.getvalue()
                    if not batch:
                        break
                    buf.seek(0)
                    buf.truncate()
        return StreamingResponse(stream(),media_type='text/csv',headers={
            'Content-Disposition':f'attachment; filename="{session}-filtered.csv"'})
    with readonly(INDEX) as db:
        db.row_factory = sqlite3.Row
        rows = [dict(r) for r in db.execute(sql+' LIMIT 30 OFFSET ?',args+[page*30])]
    total,hist = histogram(where,tuple(args),feature)
    return dict(rows=rows,total=total,hist=hist)


@lru_cache(maxsize=128)
def histogram(where,args,feature):
    if len(args)==3 or feature!='energy_eu':
        index = 'code' if len(args)==3 else 'hit'
        where = where.replace('FROM hits',f'FROM hits INDEXED BY {index}')
    with readonly(INDEX) as db:
        x = np.fromiter((r[0] for r in db.execute('SELECT '+feature+where,args)),float)
    if not len(x):
        return 0,[]
    counts,edges = np.histogram(np.log10(x),bins=32)
    return len(x),[[float(10**edges[i]),float(10**edges[i+1]),int(n)] for i,n in enumerate(counts)]


if (ROOT/'web/dist').exists():
    app.mount('/',StaticFiles(directory=ROOT/'web/dist',html=True))
