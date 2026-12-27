"""Deterministic figures for the local AE audit."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from .data_loader import REPORT

TEAL, ORANGE = "#006b72", "#bd4b1c"


def save(fig,name):
    for fmt in ("svg","png"):
        fig.savefig(REPORT/"phase2"/f"{name}.{fmt}",dpi=320,
                    metadata={"Date":None} if fmt=="svg" else {})
    plt.close(fig)


def draw(sessions, windows, statistics, review, spearman):
    plt.rcParams.update({"svg.hashsalt":"cfrp2","font.size":9,"axes.spines.top":False,
                         "axes.spines.right":False,"axes.titleweight":"bold"})
    fig,ax = plt.subplots(figsize=(9,3),layout="constrained")
    ax.axis("off")
    for i,label in enumerate(["17 PRIDB files","19 marker intervals","Channel 1","1,084,751 hits"]):
        ax.text(.12+.25*i,.6,label,ha="center",color="white",
                bbox=dict(boxstyle="round,pad=.7",fc=TEAL,ec="none"))
        if i:
            ax.annotate("",(.04+.25*i,.61),(-.04+.25*i,.61),arrowprops=dict(arrowstyle="->"))
    ax.text(.5,.24,"Specimens and fatigue cycles unresolved   •   Hit key = source + SetID",
            color=ORANGE,ha="center")
    ax.set_title("Observation hierarchy")
    save(fig,"hierarchy")

    s = sessions.set_index("session")
    labels = [f"{k}    {v[9:-6]}    ?" for k,v in s.source.items()]
    fig,ax = plt.subplots(figsize=(8,6),layout="constrained")
    ax.barh(labels,s.seconds,color=TEAL)
    ax.invert_yaxis()
    ax.set(xscale="log",xlabel="Marker span (s)",title="Interval     Source suffix     Specimen (?)")
    save(fig,"mapping")

    fig,ax = plt.subplots(figsize=(9,4),layout="constrained")
    ax.bar(s.index,s.hits_per_s,color=TEAL,label="Channel 1")
    ax.set(yscale="log",ylabel="Recorded hits / s",xlabel="Marker interval",
           title="Sensor activity over recorded time • thresholds vary")
    ax.legend()
    save(fig,"sensor")
    fig,axes = plt.subplots(1,3,figsize=(10,6),layout="constrained")
    for ax,col,title in zip(axes,["amplitude_uV","energy_eu","duration_us"],
                            ["Amplitude (µV)","Energy (eu)","Duration (µs)"]):
        t = statistics[statistics.field==col]
        ax.hlines(t.session,t["10%"],t["90%"],color=TEAL,lw=3)
        ax.scatter(t["50%"],t.session,color=ORANGE,zorder=3)
        ax.set(xscale="symlog",xlabel=title)
        ax.invert_yaxis()
    fig.suptitle("Within-interval distributions   |   teal P10–P90, orange median")
    save(fig,"distributions")
    for name,col,title in [("cumulative","cum_hits","Cumulative channel hits"),
                           ("energy","cum_eu","Cumulative instrument energy (eu)")]:
        fig,axes = plt.subplots(5,4,figsize=(12,10),layout="constrained")
        for ax,(k,t) in zip(axes.flat,windows.groupby("session")):
            ax.step(np.r_[0,t.end_s-t.start_s.iloc[0]],np.r_[0,t[col]],where="post",color=TEAL)
            ax.set_title(k,loc="left")
            ax.ticklabel_format(style="sci",scilimits=(-2,4))
        axes.flat[-1].axis("off")
        axes.flat[-1].text(0,.4,"600 s bins + final remainder\nIndependent scales")
        fig.suptitle(title,weight="bold")
        fig.supxlabel("Acquisition seconds since Resume")
        save(fig,name)

    matrix = spearman.groupby("field").median(numeric_only=True)
    matrix = matrix.loc[matrix.columns]
    fig,ax = plt.subplots(figsize=(7,6),layout="constrained")
    im = ax.imshow(matrix,vmin=-1,vmax=1,cmap="RdBu")
    ax.set_xticks(range(len(matrix)),matrix.columns,rotation=40,ha="right")
    ax.set_yticks(range(len(matrix)),matrix.index)
    for (i,j),v in np.ndenumerate(matrix.values):
        ax.text(j,i,f"{v:.2f}",ha="center",va="center",color="white" if abs(v)>.55 else "black")
    fig.colorbar(im,ax=ax,label="Median Spearman ρ")
    ax.set_title("Within-interval associations • defined pairs only")
    save(fig,"correlations")

    fig,(ax,bx) = plt.subplots(2,1,figsize=(10,6),layout="constrained")
    m = statistics.groupby("field")[["missing","count"]].sum()
    ax.bar(m.index,100*m["count"]/m.sum(axis=1),color=TEAL)
    ax.tick_params(axis="x",rotation=40)
    ax.set(ylabel="Present (%)",title="Hit field completeness • pooled")
    bx.bar(s.index,100*s.flagged/s.hits,color=ORANGE)
    bx.set(ylabel="Nonzero status (%)",xlabel="Marker interval",title="Review flags • all hits retained")
    save(fig,"quality")
