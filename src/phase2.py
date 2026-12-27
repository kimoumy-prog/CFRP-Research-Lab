"""Marker-bounded, recording-local validation. Run from the repository root."""
import json
import hashlib
import numpy as np
import pandas as pd
from .data_loader import RAW, REPORT, readonly, hits, inventory

DEST = REPORT / "phase2"
FEATURES = ["amplitude_uV", "duration_us", "rise_us", "Counts", "energy_eu",
            "strength_nVs", "rms_uV"]


def segments(markers):
    edges = [m for m in markers if m["Data"].endswith(("Resume", "Suspend"))]
    if len(edges) % 2 or not edges:
        raise ValueError("Incomplete markers")
    for a, b in zip(edges[::2], edges[1::2]):
        inside = [m for m in markers if a["SetID"] < m["SetID"] < b["SetID"]]
        stamp, = [m["Data"] for m in inside if m["SetType"] == 5]
        zone, = [m["Data"].split()[1] for m in inside if m["Data"].startswith("TimeZone")]
        if not (a["Data"].endswith("Resume") and b["Data"].endswith("Suspend")
                and a["Time"] < b["Time"]):
            raise ValueError("Invalid interval")
        yield a, b, stamp + zone


def windows(x, start, end):
    # Include empty windows and the final partial exposure.
    n = int(np.ceil((end-start)/600))
    idx = np.minimum(((x.time_s-start)//600).astype(int), n-1)
    g = x.groupby(idx)
    w = g.agg(hits=("SetID","size"), energy_eu=("energy_eu","sum"),
              flags=("Status",lambda s: s.ne(0).sum())).reindex(range(n), fill_value=0)
    for q in (.1,.5,.9):
        w[f"amp_p{int(q*100)}_uV"] = g.amplitude_uV.quantile(q)
    w["threshold_min_uV"] = g.threshold_uV.min()
    w["threshold_max_uV"] = g.threshold_uV.max()
    w["start_s"] = start + w.index*600
    w["end_s"] = np.minimum(w.start_s+600,end)
    w["seconds"] = w.end_s-w.start_s
    w["hits_per_s"] = w.hits/w.seconds
    w["rolling3_hits_per_s"] = w.hits.rolling(3).sum()/w.seconds.rolling(3).sum()
    w["cum_hits"] = w.hits.cumsum()
    w["cum_eu"] = w.energy_eu.cumsum()
    return w


def run():
    DEST.mkdir(exist_ok=True)
    baseline = json.loads((REPORT/"inventory.json").read_text())
    if inventory() != baseline:
        raise ValueError("Raw baseline mismatch")
    meta = json.loads((REPORT/"metadata.json").read_text())
    sessions, bins, stats, extreme, corr = [], [], [], [], []
    for name, info in meta.items():
        if not name.endswith(".pridb"):
            continue
        with readonly(RAW/name) as db:
            data = hits(db).apply(pd.to_numeric)
            units = dict(db.execute("SELECT field,Unit FROM ae_fieldinfo"))
            fileinfo = dict(db.execute("SELECT Key,Value FROM ae_globalinfo"))
            markers = pd.read_sql_query("SELECT * FROM view_ae_markers ORDER BY SetID",db)
        if units != {i["field"]:i["Unit"] for i in meta[next(iter(meta))]["ae_fieldinfo"]}:
            raise ValueError("Unit drift")
        if fileinfo["TimeBase"] != "10000000" or not data.channel.eq(1).all():
            raise ValueError("Unexpected clock or channel")
        covered = np.zeros(len(data),dtype=int)
        for a,b,stamp in segments(markers.to_dict("records")):
            sid = f"S{len(sessions)+1:02}"
            mask = data.SetID.between(a["SetID"],b["SetID"])
            covered += mask.to_numpy()
            x = data.loc[mask]
            start,end = a["Time"],b["Time"]
            if not x.time_s.between(start,end).all():
                raise ValueError("Hit outside markers")
            delta = x.time_s.diff()
            w = windows(x,start,end)
            bins.append(w.assign(session=sid))
            limit = x.energy_eu.quantile(.999)
            extreme.append(x.loc[x.energy_eu.ge(limit) | x.Status.ne(0)].assign(
                session=sid, source=name, upper_tail=lambda t:t.energy_eu.ge(limit)))
            sessions.append(dict(session=sid,source=name,file_id=fileinfo["FileID"],
                resume_id=a["SetID"],suspend_id=b["SetID"],resume_local=stamp,
                start_s=start,end_s=end,seconds=end-start,channel=1,hits=len(x),
                hits_per_s=len(x)/(end-start),energy_eu=x.energy_eu.sum(),
                thresholds_uV="|".join(map(str,x.threshold_uV.unique())),
                mapping="high: markers and SetID", specimen=None,cycles=None,outcome=None,
                load="unresolved" if "45_" in name else "low: R=0.5, in phase?",
                specimen_confidence="unknown",max_gap_s=delta.max(),non_increasing=(delta<=0).sum(),
                duplicates=x.drop(columns=["SetID","TRAI"]).duplicated().sum(),
                flagged=x.Status.ne(0).sum(),below_thr=(x.amplitude_uV<x.threshold_uV).sum(),
                rise_gt_duration=(x.rise_us>x.duration_us).sum(),tail_cut_eu=limit))
            s = x.describe(percentiles=[.01,.1,.5,.9,.99]).T
            s["missing"] = x.isna().sum()
            s["negative"] = x.lt(0).sum()
            s["zero"] = x.eq(0).sum()
            s["infinite"] = np.isinf(x).sum()
            stats.append(s.rename_axis("field").reset_index().assign(session=sid))
            corr.append(x[FEATURES].corr(method="spearman",min_periods=3)
                        .rename_axis("field").reset_index().assign(session=sid))
        if not (covered==1).all():
            raise ValueError("Ambiguous session")
    tables = dict(sessions=pd.DataFrame(sessions),windows=pd.concat(bins),
                  statistics=pd.concat(stats),review=pd.concat(extreme),spearman=pd.concat(corr))
    for k,v in tables.items():
        v.to_csv(DEST/f"{k}.csv",index=False,lineterminator="\n")
    from .phase2_figures import draw
    draw(**tables)
    manifest = {f.name:hashlib.sha256(f.read_bytes()).hexdigest()
                for f in sorted(DEST.iterdir()) if f.suffix in (".csv",".png",".svg")}
    (DEST/"manifest.json").write_text(json.dumps(manifest,indent=2))


if __name__ == "__main__":
    run()
