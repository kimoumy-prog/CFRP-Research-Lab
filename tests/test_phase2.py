import hashlib
import json
import numpy as np
import pandas as pd
import pytest
from src.phase2 import DEST, REPORT, segments

s = pd.read_csv(DEST/"sessions.csv").set_index("session")
w = pd.read_csv(DEST/"windows.csv")
t = pd.read_csv(DEST/"statistics.csv")


def test_scope():
    assert len(s)==19 and s.file_id.nunique()==s.source.nunique()==17
    assert s.groupby("source").hits.sum().to_dict()==pd.read_csv(
        REPORT/"summary.csv").set_index("source").hits.to_dict()
    assert s[["specimen","cycles","outcome"]].isna().all().all()
    assert s.channel.eq(1).all() and s.groupby("source").start_s.min().eq(0).all()
    assert (s.resume_id < s.suspend_id).all()
    assert s.flagged.sum()==316


def test_invalid_markers():
    with pytest.raises(ValueError):
        list(segments([dict(Data="Resume")]))


def test_physics():
    assert not s[["duplicates","non_increasing","below_thr","rise_gt_duration"]].any().any()
    assert not t[["infinite","negative"]].any().any()
    assert set(t.loc[t.missing.gt(0),"field"])=={"PCTA","PCTD","pa0_mV"}
    assert t.missing.sum()==3*s.hits.sum()
    r = pd.read_csv(DEST/"review.csv")
    assert not r.duplicated(["source","SetID"]).any()
    assert r.Status.ne(0).sum()==s.flagged.sum()
    assert r.energy_eu.max()==t.loc[t.field.eq("energy_eu"),"max"].max()


@pytest.mark.parametrize("key",s.index)
def test_windows(key):
    x = w[w.session==key]
    a = s.loc[key]
    assert x.seconds.between(0,600.000001,inclusive="right").all()
    np.testing.assert_allclose(x.end_s.values[:-1],x.start_s.values[1:])
    assert x.seconds.sum()==pytest.approx(a.end_s-a.start_s)
    assert x.hits.sum()==a.hits and x["flags"].sum()==a.flagged
    assert x.energy_eu.sum()==pytest.approx(a.energy_eu)
    np.testing.assert_allclose(x.hits_per_s*x.seconds,x.hits)
    np.testing.assert_allclose(x.energy_eu.cumsum(),x.cum_eu)
    np.testing.assert_array_equal(x.hits.cumsum(),x.cum_hits)
    assert x.rolling3_hits_per_s.iloc[:2].isna().all()


def test_outputs():
    manifest = json.loads((DEST/"manifest.json").read_text())
    assert len(manifest)==21
    for name,digest in manifest.items():
        assert hashlib.sha256((DEST/name).read_bytes()).hexdigest()==digest
    for f in DEST.glob("*.png"):
        assert f.with_suffix(".svg").exists() and f.stat().st_size>10000
