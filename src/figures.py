"""Phase 1 descriptive plots. Never join clocks between recordings."""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from .data_loader import OUT, REPORT

DEST = REPORT / "figures"


def save(fig, name):
    fig.savefig(DEST / (name+".png"), dpi=190, bbox_inches="tight")
    plt.close(fig)


def run():
    DEST.mkdir(exist_ok=True)
    plt.rcParams.update({"axes.spines.top":False, "axes.spines.right":False,
        "font.size":10, "axes.titleweight":"bold", "axes.labelcolor":"#243854"})
    summary = pd.read_csv(REPORT / "summary.csv")
    labels = [s[9:-6] for s in summary.source]
    fig, ax = plt.subplots(figsize=(10,4))
    ax.bar(labels, summary.hits, color="#176b79")
    ax.set(yscale="log", ylabel="Recorded hits", xlabel="Source suffix",
           title="AE hits by recording  |  unequal observation periods and thresholds")
    ax.tick_params(axis="x", rotation=40)
    save(fig,"hit_counts")

    fig, axes = plt.subplots(6,3, figsize=(11,12), layout="constrained")
    fig.suptitle("Cumulative hits by recording  •  independent time and count scales", weight="bold")
    fig.supxlabel("PRIDB time (s)")
    fig.supylabel("Cumulative hits")
    frames = []
    for ax, label, name in zip(axes.flat, labels, summary.source):
        data = pd.read_csv(OUT / (name+".csv.gz"),
                           usecols=["time_s","amplitude_uV","energy_eu","threshold_uV","Status"])
        frames.append(data)
        ax.step(data.time_s, np.arange(1,len(data)+1), color="#176b79", lw=1)
        ax.set_title(label, loc="left", fontsize=10)
        ax.tick_params(labelsize=8)
        for t in data.time_s[data.threshold_uV.diff().abs()>0]:
            ax.axvline(t, color="#cb582a", ls="--")
    axes.flat[-1].axis("off")
    axes.flat[-1].text(0,.5,"Dashed line = threshold change\nCurves span first to last hit.")
    save(fig,"temporal_evolution")
    data = pd.concat(frames, ignore_index=True)
    print(data.describe().to_string(), data.Status.value_counts())
    for column, title, unit in [("amplitude_uV","Amplitude","µV"),("energy_eu","Energy","eu")]:
        fig, ax = plt.subplots(figsize=(8,4.5))
        positive = data[data[column]>0]
        edges = np.geomspace(positive[column].min(),positive[column].max(),81)
        for (thr, group), color in zip(positive.groupby("threshold_uV"),["#176b79","#d05a28","#564392"]):
            ax.hist(group[column], bins=edges, histtype="step", lw=1.5, color=color,
                    weights=np.full(len(group),100/len(group)), label=f"{thr:.2f} µV   (n={len(group):,})")
        ax.set(xscale="log", xlabel=f"{title} ({unit})", ylabel="Hits per bin within threshold (%)",
               title=f"{title} distribution by acquisition threshold")
        ax.legend(title="Threshold • positive values", frameon=False)
        save(fig,title.lower())


if __name__ == "__main__":
    run()
