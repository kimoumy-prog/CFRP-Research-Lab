# Phase 3 • acoustic signature review

## Findings

All 1,084,751 detections in 17 databases were scored in batches of at most 50,000. The reference event model fitted a reproducible interval-capped sample of 6104. The window model fitted 1485 active bins. Monitoring retains all 5147 bins within 19 marker intervals. Files and intervals are separate from physical specimens.

Three descriptive bands cover 450498, 611797 and 22456 hits. This resolution preserves a middle band for review. A two-center solution has better silhouette. The first two event PCs explain 86.3% of standardized log variance. Differences among recording intervals account for a quarter of that two-axis scatter. The groups vary more under rescaling than across seeds.

Of 52 sampled events meeting the two-method review rule, 51 have nonzero instrument status. Their high amplitudes warrant a saturation check. The 127 offline activity changes include overlapping detections. Neither screen establishes a damage mechanism.

## Inspection research workflow

1. In the [executed notebook](../notebooks/03_unsupervised_analysis.ipynb), choose an interval with selection and rerun. The example uses S10 because it contains the most hits. Confirm the source, marker boundaries, channel, exposure and trigger settings against the [Phase 2 ledger](phase2/sessions.csv).
2. Review missing intervals, short bins, threshold transitions and flags before comparing [signature fractions](phase3/v1/evolution.svg). For S09 examine both threshold strata. No activity in a bin cannot prove acquisition uptime.
3. Review sampled consensus votes and the [population queue](phase3/v1/review.csv) separately. Retrieve the exact source and SetID. Record status, peak, duration, acquisition settings and any corroboration in the inspection record.
4. Examine [activity](phase3/v1/index.svg), cumulative energy, mean forest score and [shift candidates](phase3/v1/changes.svg) in the selected clock only. Check sensitivity to weighting and exposure.
5. Review mixture ambiguity, [seed stability](phase3/v1/stability.svg) and [preprocessing sensitivity](phase3/v1/sensitivity.svg). Obtain independent machine records and inspection evidence before any physical attribution.

No flight-safety, maintenance, localization or remaining-life decision is supported. The main outstanding evidence is a specimen ledger, firmware status definitions, trigger and saturation history, synchronized mechanical logs and independent damage observations.

## Methods and outputs

All 50 automated tests passed in 15.57 s, including the 18-file raw integrity check. All notebooks executed and passed format validation. Phase 1 and 2 reruns used separate output copies. After correcting the rolling-median plot, the full rerun matched SHA-256 for 18 CSV tables including the supplementary audits, two model bundles and 26 graphics against separately generated outputs.

- [Model comparison](MODEL_COMPARISON.md) covers transforms, [variance](phase3/v1/variance.svg), [axes](phase3/v1/axes.svg), projections and competing partitions.
- [Signature interpretation](CLUSTER_INTERPRETATION.md) separates measurements and hypotheses.
- [Anomaly analysis](ANOMALY_ANALYSIS.md) explains the review budget and sample coverage.
- [Robustness](ROBUSTNESS_VALIDATION.md) reports grouped evaluation and uncertainty limits.
- [Index definition](ACOUSTIC_ACTIVITY_INDEX.md) documents reference values and offline detection.

The [configuration](../phase3.json) and [reproduction commands](../README.md) use CPU libraries. The v1 event and window joblib bundles contain scaling, PCA, incremental PCA, K-means ordering, forest and robust references. Apply log1p to the stored column order before scaling. Exploratory alternatives and UMAP are regenerated from configuration. The [manifest](phase3/v1/manifest.json) covers versioned tables, models and 13 figure pairs in SVG and 300 dpi PNG.

The completed [main run](phase3/v1/run.json) took 95.47 wall seconds with a Windows process peak working set of 393.93 MiB using a warmed compilation cache. This excludes installation, first-use compilation, supplementary audits, notebook execution and tests. The local pinned UMAP release used its legacy layout default.
