# Phase 2 | Physical validation and experimental traceability

**Decision.** The local data support descriptive monitoring of detected acoustic activity. No individual tube, failure or cycle history can be authenticated. All 1,084,751 channel hits map uniquely to 19 acquisition intervals in 17 files. These intervals are analysis units, with unknown dependence.

See the [experiment and sources](EXPERIMENTAL_PROTOCOL.md), [feature definitions](FEATURE_DICTIONARY.md), [limitations](DATA_LIMITATIONS.md), [modelling decision](ML_FEASIBILITY.md) and [executed notebook](../notebooks/02_physical_validation.ipynb).

## Traceability and measurement checks

The [inventory](phase2/sessions.csv) connects the [hierarchy](phase2/hierarchy.svg) to the [source mapping](phase2/mapping.svg). Files 01 and 15 each have two intervals. The first interval of 15 contains one hit in 0.813 s. Its quantiles have no distributional resolution. All source clocks begin at zero. No elapsed times were joined across intervals.

[Field statistics](phase2/statistics.csv) and [quality dashboard](phase2/quality.svg) show three entirely absent hit fields (PCTA, PCTD, PA0), complete remaining descriptors, no infinities, no negative measurements, no amplitude below threshold and no rise time exceeding duration. No repeated or decreasing hit times or duplicate measurement rows including time after excluding SetID and TRAI were found. These checks establish internal consistency. The 18 original files match the Phase 1 SHA-256 baseline.

## Activity and extremes

- [Sensor comparison](phase2/sensor.svg) covers channel 1 across intervals. File 09 (S10) supplies 641,799 hits, 59.2% of all observations, at 3.798 recorded hits/s. In contrast S02 contains 114 hits over 525,334.3 acquisition seconds. Exposure and detection settings confound comparisons. No second channel contributed hits.
- [Distributions](phase2/distributions.svg) show the central 80% and median. File 08 (S09) has 80 hits near a 1000 µV threshold and 35,577 near 630 µV. Its lower threshold admits weaker signals. S19 has a separate threshold near 501 µV.
- [Window data](phase2/windows.csv) contain 5,147 consecutive bins within marker pairs. Each starts at Resume or a 600 s multiple thereafter. Bins exclude the right boundary except the final endpoint. Rates divide observed hits by actual marker-clock seconds including partial bins. The trailing three-bin rate divides summed hits by summed seconds. Empty bins carry zero activity and undefined amplitude quantiles. Threshold extrema describe observed hits only. No uptime correction or mechanical loading assumption is applied.
- [Cumulative hits](phase2/cumulative.svg) and [energy](phase2/energy.svg) reset at Resume. Steps occur at bin ends. A single extreme can dominate a step. The largest hit (file 15, S17, SetID 204180) reaches 9.356 billion eu with Status 273. Neither a step nor a quiet interval establishes damage or arrest.
- [Review queue](phase2/review.csv) includes all 316 nonzero status hits and all hits at or above their interval energy P99.9. Of 1,097 upper-tail records, 207 have nonzero status, compared with 109 among the other 1,083,654. Short intervals necessarily contribute maxima. This enrichment warrants checks for clipping and acquisition effects. Status may itself depend on signal magnitude. Physical bursts, noise and electronics remain unresolved. No observations were removed.
- [Spearman matrices](phase2/spearman.csv) use within-interval ranks, minimum three paired measurements. Constant features or insufficient data give missing correlations. The [heatmap](phase2/correlations.svg) takes the unweighted median of defined coefficients. Duration and energy have median ρ ≈ 0.933 across 18 intervals. Longer transients can integrate more energy. Shared measurement definitions and serial dependence preclude a causal interpretation.

## Verification

Two complete runs produced identical [SHA-256 manifests](phase2/manifest.json) for five CSVs and eight figures in both 320 dpi PNG and SVG. Reproducibility applies to the local locked environment. The executed notebook passed nbformat validation. All 44 tests passed (21 original and 23 additional cases). No predictive training, artificial labels or remote publication occurred.

First obtain the file-to-tube ledger and synchronized machine logs. Decode flags and establish censoring before testing any association with independent stiffness or inspection trajectories.
