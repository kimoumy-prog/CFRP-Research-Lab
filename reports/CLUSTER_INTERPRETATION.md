# Acoustic signatures

The reference K-means partition orders groups by ascending centroid in transformed energy. Event and window partitions have separate fits. Codes 0, 1 and 2 denote Acoustic Signature A, B and C within their respective design. DBSCAN-family noise has code −1 in a separate column. GMM ambiguity belongs to the mixture alone.

| Event signature | All assigned hits | Sample median peak (µV) | Duration (µs) | Energy (eu) | Crossings |
|---|---:|---:|---:|---:|---:|
| A | 450498 | 816 | 2.90 | 883 | 1 |
| B | 611797 | 1518 | 95.30 | 4437 | 8 |
| C | 22456 | 15944 | 697.75 | 855172 | 87 |

The fitted partition separates short low-magnitude hits from longer bursts with more crossings. Window A often has zero amplitude spread. Window B has median energy flux 48 eu/s and C about 17945 eu/s. Count, trigger level and observation span can shift a window's profile even at unchanged material state.

[Context diagnostics](phase3/context.csv) divide between-category sums of squared distances by total scatter in each map. For hits, interval means account for 25.9% of two-axis PCA scatter and 33.4% in UMAP. Status presence accounts for 16.5% and 1.9%, and threshold for about 3% in each. For windows the interval shares reach 38.4% and 38.7%. Factors overlap and these marginal ratios cannot be added. UMAP distances depend on embedding geometry.

Normalized mutual information between hit group and interval, exact status and threshold is 0.071, 0.064 and 0.006 respectively in the sample. Weak marginal overlap with threshold does not remove its truncation effect. Acquisition context is visible in the maps, and signature assignments vary under preprocessing. Recurrent descriptor patterns warrant further controlled experiments. Mechanism identification would require synchronized independent observations. A single active channel cannot resolve sensor variability or location.

See [profiles](phase3/v1/profiles.svg), [hits](phase3/v1/event_maps.svg), [windows](phase3/v1/window_maps.svg) and [evolution](phase3/v1/evolution.svg).
