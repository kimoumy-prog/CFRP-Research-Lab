# Comparison of acoustic partitions

[Events](phase3/v1/event_models.csv) and [active windows](phase3/v1/window_models.csv) each have 28 runs. Inputs are log1p in Phase 2 units followed by StandardScaler. No model uses acquisition identifiers, elapsed time, status or threshold as descriptors. Log compression preserves ordering and allows zero crossings. Signal strength was held out to limit redundant integrated magnitude information. Duration and energy already share median within-interval rank correlation 0.933. The reduced design omits energy. The three entirely absent auxiliary columns are excluded. Missing required inputs stop training.

The event design uses peak, duration, rise, crossings, energy and RMS. Reservoir-like sampling retains the 400 smallest seeded random priorities per interval or all available hits when fewer. S10 contributes 400 of 6104 rather than 641799 of 1084751. This estimates a capped interval mixture, not population prevalence. Window inputs are hit and energy rates, median amplitude and P90 minus P10 amplitude. A one-hit window has zero spread by construction.

| Reference seed 37 | Event silhouette | Window silhouette |
|---|---:|---:|
| K-means k=2 | 0.403 | 0.437 |
| K-means k=3 | 0.374 | 0.432 |
| HDBSCAN | 0.437 | 0.507 |

K-means at three centers is a prespecified descriptive resolution with a middle band. Two centers give slightly higher silhouette. At k=3 event MiniBatch scores 0.322 and GMM 0.331. The GMM event BIC falls from 52154 to 48077 to 44580 over k=2–4. Mean mixture ambiguity (1 minus largest posterior) increases from 0.038 to 0.054 to 0.086. Extra components can describe skew. They do not establish separate physical populations.

HDBSCAN uses minimum cluster size 25 and eight neighbors. It leaves 48.9% of hits and 28.6% of windows outside clusters, retaining 42 and four groups respectively. Its scores on retained points are selective. Compare silhouette on at most 1200 fixed-seed points, Davies–Bouldin (smaller), Calinski–Harabasz (larger), coverage and seed stability together. AIC/BIC are comparable within the same transformed design. HDBSCAN has one deterministic fit, so its self-ARI is uninformative.

PCA axes are unit eigenvectors of standardized log features. Both full and 256-row incremental fits retain the full basis for a numerical comparison. PC1 and PC2 jointly explain 86.30% for hits and 79.39% for windows. The incremental fit offers a streaming option without a variance advantage here. UMAP uses 15 neighbors and seed 37 for visual exploration only. Clustering operates in descriptor space. See [event axes](phase3/v1/event_axes.csv), [window axes](phase3/v1/window_axes.csv) and [quality](phase3/v1/quality.svg).
