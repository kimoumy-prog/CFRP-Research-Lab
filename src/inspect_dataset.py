"""Capture the SQLite schema, acquisition settings and ancillary streams."""
import json
import sqlite3
import zlib
from .data_loader import RAW, OUT, REPORT, inventory, readonly, rows


def audit():
    OUT.mkdir(parents=True, exist_ok=True)
    REPORT.mkdir(exist_ok=True)
    files = inventory()
    baseline = REPORT / "inventory.json"
    if baseline.exists() and json.loads(baseline.read_text()) != files:
        raise RuntimeError("Raw inventory differs from baseline")
    baseline.write_text(json.dumps(files, indent=2))
    metadata = {}
    for name in files:
        path = RAW / name
        if path.suffix.lower() == ".vaex":
            # Retain a readable setup copy without resolving XML references.
            metadata[name] = {"header": path.read_text(encoding="utf-8-sig")[:500]}
            continue
        if path.suffix.lower() != ".pridb":
            continue
        with readonly(path) as db:
            info = metadata[name] = {}
            info["schema"] = rows(db, "SELECT name,type,sql FROM sqlite_master")
            info["counts"] = {
                item["name"]: db.execute('SELECT count(*) FROM "' +
                    item["name"].replace('"', '""') + '"').fetchone()[0]
                for item in info["schema"] if item["type"] in ("table", "view")}
            for table in ("ae_globalinfo", "ae_params", "ae_fieldinfo", "view_ae_markers"):
                info[table] = rows(db, "SELECT * FROM " + table)
            info["streams"] = rows(db, """
                SELECT SetType, Chan, count(*) n, min(Time) first_s, max(Time) last_s,
                       count(PA0) n_pa0, min(PA0) min_mV, max(PA0) max_mV
                FROM view_ae_data GROUP BY SetType, Chan""")
            info["timing"] = rows(db, """
                WITH intervals AS (
                    SELECT SetType, Time-lag(Time) OVER
                    (PARTITION BY SetType ORDER BY SetID) dt FROM ae_data)
                SELECT SetType, min(dt) min_ticks, max(dt) max_ticks,
                       sum(dt<0) backwards, sum(dt=0) ties
                FROM intervals GROUP BY SetType""")
            for key, data in db.execute("SELECT ID,cast(Data AS blob) FROM acq_setup"):
                (OUT / f"{path.name}.{key}.xml").write_bytes(zlib.decompress(data))
            print(name, flush=True)
    (REPORT / "metadata.json").write_text(json.dumps(metadata, indent=2))
    if inventory() != files:
        raise RuntimeError("Raw inputs changed")


if __name__ == "__main__":
    audit()
