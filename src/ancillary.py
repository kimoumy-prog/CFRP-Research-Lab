"""Export non-hit measurements without resampling or aligning clocks."""
import sqlite3
import json
from contextlib import closing
from .data_loader import RAW, REPORT, OUT, inventory


def run():
    baseline = json.loads((REPORT/"inventory.json").read_text())
    if inventory() != baseline:
        raise ValueError("Raw files changed")
    target = OUT/"ancillary.tmp"
    with closing(sqlite3.connect(target, uri=True)) as db:
        db.execute("DROP TABLE IF EXISTS streams")
        db.execute("""CREATE TABLE streams(source TEXT, SetID INTEGER, SetType INTEGER,
            time_s REAL, channel INTEGER, Status INTEGER, PCTD INTEGER, PCTA INTEGER,
            pa0_mV REAL, threshold_uV REAL, energy_eu REAL, strength_nVs REAL, rms_uV REAL)""")
        for name in baseline:
            if name.lower().endswith(".pridb"):
                uri = (RAW/name).as_uri()+"?mode=ro&immutable=1"
                db.execute("ATTACH DATABASE ? AS raw", (uri,))
                with db:
                    db.execute("""INSERT INTO main.streams
                        SELECT ?,SetID,SetType,Time,Chan,Status,PCTD,PCTA,PA0,Thr,Eny,SS,RMS
                        FROM raw.view_ae_data WHERE SetType IN (1,3)""", (name,))
                db.execute("DETACH DATABASE raw")
    target.replace(OUT/"ancillary.sqlite")


if __name__ == "__main__":
    run()
