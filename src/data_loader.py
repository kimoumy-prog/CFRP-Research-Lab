"""Read static Vallen exports. Paths are relative to this project."""
import hashlib
import sqlite3
from contextlib import closing
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "Data/raw"
OUT = ROOT / "Data/processed"
REPORT = ROOT / "reports"


def inventory():
    result = {}
    for path in sorted(RAW.rglob("*")):
        if path.is_file():
            with path.open("rb") as stream:
                digest = hashlib.file_digest(stream, "sha256").hexdigest()
            result[path.relative_to(RAW).as_posix()] = dict(
                bytes=path.stat().st_size, sha256=digest)
    return result


def readonly(path):
    return closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro&immutable=1", uri=True))


def rows(connection, sql):
    cursor = connection.execute(sql)
    names = [item[0] for item in cursor.description]
    return [dict(zip(names, row)) for row in cursor]


def hits(connection):
    import pandas as pd
    return pd.read_sql_query("""
        SELECT SetID, Time AS time_s, Chan AS channel, Status, Thr AS threshold_uV,
               Amp AS amplitude_uV, RiseT AS rise_us, Dur AS duration_us,
               Eny AS energy_eu, SS AS strength_nVs, RMS AS rms_uV,
               Counts, TRAI, PCTD, PCTA, PA0 AS pa0_mV
        FROM view_ae_data WHERE SetType=2 ORDER BY SetID""", connection)
