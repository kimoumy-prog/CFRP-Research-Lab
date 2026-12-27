"""Lossless selection of calibrated hits, with independent reader checks."""
import json
import numpy as np
import pandas as pd
import vallenae
from defusedxml import ElementTree
from .data_loader import RAW, REPORT, OUT, inventory, readonly, hits


def validate(path, frame, expected):
    if len(frame) != expected or not frame.SetID.is_unique:
        raise ValueError(f"Count or key mismatch in {path}")
    with vallenae.io.PriDatabase(path, mode="ro") as db:
        record = next(iter(db.iread_hits()))
    row = frame.iloc[0]
    np.testing.assert_allclose(
        [record.set_id, record.time, record.channel, record.amplitude,
         record.duration, record.energy, record.threshold, record.rise_time],
        [row.SetID, row.time_s, row.channel, row.amplitude_uV*1e-6,
         row.duration_us*1e-6, row.energy_eu, row.threshold_uV*1e-6,
         row.rise_us*1e-6], rtol=1e-8)


def run():
    files = json.loads((REPORT / "inventory.json").read_text())
    metadata = json.loads((REPORT / "metadata.json").read_text())
    if inventory() != files:
        raise ValueError("Raw baseline mismatch")
    summaries, missing, settings = [], {}, {}
    for name, info in metadata.items():
        path = RAW / name
        if path.suffix.lower() == ".vaex":
            root = ElementTree.parse(path).getroot()
            settings[name] = dict(root=root.tag, title=root.findtext("DocumentProperties/Title"),
                                  sources=[n.attrib for n in root.iter("DataSource")])
            continue
        with readonly(path) as db:
            frame = hits(db)
            counters = db.execute("SELECT min(PCTD),max(PCTD),min(PCTA),max(PCTA) FROM ae_data").fetchone()
        stream = next(s for s in info["streams"] if s["SetType"] == 2)
        validate(path, frame, stream["n"])
        missing[name] = frame.isna().sum().to_dict()
        delta = frame.time_s.diff()
        summaries.append(dict(source=name, hits=len(frame), channels=frame.channel.nunique(),
            min_s=frame.time_s.min(), max_s=frame.time_s.max(), max_gap_s=delta.max(),
            backwards=(delta<0).sum(), tied_times=frame.time_s.duplicated().sum(),
            duplicates=frame.drop(columns=["SetID","TRAI"]).duplicated().sum(),
            median_uV=frame.amplitude_uV.median(), median_eu=frame.energy_eu.median(),
            thresholds_uV="|".join(map(str,frame.threshold_uV.unique())),
            counter_ranges=str(counters), nonzero_status=frame.Status.ne(0).sum()))
        frame.insert(0,"source",name)
        frame.to_csv(OUT / (path.name+".csv.gz"), index=False,
                     compression=dict(method="gzip", compresslevel=1, mtime=0))
        print(name, len(frame), flush=True)
    pd.DataFrame(summaries).to_csv(REPORT / "summary.csv", index=False)
    for key, data in (("missing",missing),("visualae",settings)):
        (REPORT / f"{key}.json").write_text(json.dumps(data, indent=2))
    if inventory() != files:
        raise ValueError("Raw files changed")


if __name__ == "__main__":
    run()
