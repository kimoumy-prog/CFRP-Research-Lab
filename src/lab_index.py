"""Disposable local index of verified Phase 1 exports."""
import sqlite3
import os
from contextlib import closing
import pandas as pd
from .data_loader import ROOT, REPORT, OUT, readonly

INDEX = ROOT/'.cache'/'lab-v1.sqlite'
SESSIONS = pd.read_csv(REPORT/'phase2/sessions.csv')


def build():
    files = [OUT/(n+'.csv.gz') for n in SESSIONS.source.unique()]
    if INDEX.exists() and INDEX.stat().st_mtime > max(p.stat().st_mtime for p in
            files+[REPORT/'phase2/sessions.csv']):
        return
    INDEX.parent.mkdir(exist_ok=True)
    tmp = INDEX.with_suffix(f'.{os.getpid()}.tmp')
    with closing(sqlite3.connect(tmp)) as db:
        for p,name in zip(files,SESSIONS.source.unique()):
            bounds = SESSIONS[SESSIONS.source==name]
            for frame in pd.read_csv(p,chunksize=40000):
                frame['session'] = ''
                for s in bounds.itertuples():
                    frame.loc[frame.SetID.between(s.resume_id,s.suspend_id),'session'] = s.session
                if frame.session.eq('').any() or not frame.source.eq(name).all():
                    raise ValueError(name)
                frame.drop(columns=['PCTA','PCTD','pa0_mV']).to_sql('hits',db,index=False,if_exists='append')
        db.executescript('''
            CREATE UNIQUE INDEX hit ON hits(session,SetID);
            CREATE INDEX code ON hits(session,Status,SetID);
            CREATE INDEX energy ON hits(session,energy_eu DESC);
        ''')
        if dict(db.execute('SELECT session,count(*) FROM hits GROUP BY session')) != SESSIONS.set_index('session').hits.to_dict():
            raise ValueError('Hit counts differ')
    tmp.replace(INDEX)


if __name__=='__main__':
    build()
