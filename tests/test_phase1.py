import json
import sqlite3
import pandas as pd
import pytest
from src.data_loader import RAW, REPORT, OUT, inventory, readonly

META = json.loads((REPORT/"metadata.json").read_text())
DBS = [k for k in META if k.endswith(".pridb")]


def test_raw_integrity():
    files = inventory()
    assert files == json.loads((REPORT/"inventory.json").read_text())
    assert len(files) == 18 and len(DBS) == 17


def test_read_only():
    with readonly(RAW/DBS[0]) as db, pytest.raises(sqlite3.OperationalError, match="readonly"):
        db.execute("DELETE FROM ae_data WHERE 0")


@pytest.mark.parametrize("name", DBS)
def test_export(name):
    df = pd.read_csv(OUT/(name+".csv.gz"))
    with readonly(RAW/name) as db:
        ids = [r[0] for r in db.execute("SELECT SetID FROM ae_data WHERE SetType=2 ORDER BY SetID")]
        assert db.execute("PRAGMA quick_check").fetchone() == ("ok",)
    assert df.SetID.tolist() == ids
    assert df.source.eq(name).all() and df.channel.eq(1).all()
    assert df.time_s.is_monotonic_increasing and df.time_s.is_unique
    assert df[["amplitude_uV","energy_eu"]].gt(0).all().all()
    assert df[["PCTA","PCTD","pa0_mV"]].isna().all().all()
    assert META[name]["counts"]["ae_data"] == sum(x["n"] for x in META[name]["streams"])


def test_ancillary():
    with readonly(OUT/"ancillary.sqlite") as db:
        result = db.execute("SELECT source,SetType,count(*) FROM streams GROUP BY source,SetType")
        assert sorted(result) == sorted((name,x["SetType"],x["n"]) for name in DBS
            for x in META[name]["streams"] if x["SetType"] in (1,3))


def test_figures():
    for name in ["amplitude","energy","hit_counts","temporal_evolution"]:
        assert (REPORT/"figures"/(name+".png")).read_bytes().startswith(b"\x89PNG")
