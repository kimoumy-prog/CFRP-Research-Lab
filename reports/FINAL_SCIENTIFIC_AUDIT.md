# Independent computational audit • v1.0.0

**Phase 6 addendum.** The original archive was subsequently downloaded from Zenodo v1 and matched its published MD5 and all 18 independently hashed local files. This resolves the archive limitation recorded below. The specimen ledger is still missing.

**Scope.** This is a second computational implementation over the same local evidence. It is not an external laboratory replication or an independent specimen study. See [raw audit code](../src/independent_audit.py), [replay](../src/release_replay.py) and [protocol](EXPERIMENTAL_PROTOCOL.md).

## Raw measurements

The 18 original path, byte and SHA-256 records matched. SQLite quick_check succeeded on all 17 PRIDB files. A direct join of ae_data to ae_params on ParamID independently counted SetType 2 and reconstructed all exported numeric hit fields in SetID order. Comparisons with the original CSVs used absolute and relative tolerance 1e−8. Counts and keys also receive exact Phase 1 checks. Raw ticks divide by 10 million. Duration and rise divide by ten to microseconds. Peak and threshold use ADC_µV. RMS uses the additional factor 0.0065536. Energy and strength use ADC_TE and ADC_SS. These conversions agree with the embedded view. No independent hardware calibration is available.

The audit found 1,084,751 channel-1 hits, 19 marker intervals in 17 files and 5147 bins including 1485 active bins. A separate ordered-endpoint search reconciled counts, cumulative eu, hit rates, amplitude percentiles and signature fractions per window. PCTA, PCTD and PA0 are absent on hits. Counts describe threshold crossings. Energy is in instrument units. None of the above measures cycles or independent fracture events. The original setup and status semantics, saturation limits and specimen mapping remain unresolved.

## Sampling, statistical models and bias

The 6104 selected identifiers and descriptors matched a separate global priority sort per interval. A cap of 400 gives S10 6.553% of training rows versus 59.166% of the population (641799 hits). S16 is represented by its only hit. The flagged proportion rises from 316/1084751 (0.0291%) to 54/6104 (0.885%), about 30 times higher. The sampling strategy intentionally limits dominance but changes neighborhood densities and empirical detector thresholds. Do not extrapolate review prevalence or aggregate medians from this sample.

Eigenanalysis of the standardized log covariance reproduced both PCA variance vectors and the absolute first two scores, allowing arbitrary eigenvector signs. Combined variance is 86.30% for hits and 79.39% for active bins. Euclidean nearest-center assignment over all hits produced A 450498, B 611797 and C 22456. Both sample inertias matched. The event fit has a maximum coordinate difference of 0.00032949 standardized units between stored centers and the means after final label reassignment. This is consistent with iterative stopping tolerance. No labels were changed.

Seed ARI at k=3 was about 0.995. Event ARI under robust scaling, linear inputs and status-zero fitting was 0.690, 0.067 and 0.638. Window ARIs were 0.370, 0.002 and 0.976. The two-group event silhouette (0.403) exceeds the three-group value (0.374). HDBSCAN covered about 51.1% of sampled hits. Its selective silhouette does not establish superior physical classes. The replay reproduced mixture AIC/BIC, uncertainty, density assignments, UMAP coordinates and sensitivity tables. UMAP and GMM use the original software stack for this check.

The fold code fits scalers and K-means on the training side of each interval and file holdout. The test distance is independent of reference fitting. Agreement uses a full-data comparator and is only descriptive. The holdout is insufficient to exclude repeated tubes. Global AAI references, tail percentiles, visualization coordinates, full-fit scores and centered shift candidates must not be used as prospective validation. Grouped validation was limited to the reference K-means design.

## Instrument and monitoring checks

Refitting Isolation Forest and LOF on both designs and recomputing median/MAD deviations and empirical votes reproduced scores and votes. Of 52 sampled hits with at least two votes, 51 have nonzero status. Across the population, 298 peaks reached the observed ceiling (at least 99761.598 µV), of which 294 had nonzero status. Only 22 of the remaining 1084453 hits had such a status. This association warrants a firmware, clipping and dynamic-range audit. A code may itself depend on amplitude. Saturation, fault and damage are unconfirmed.

Independent log1p ratios using active-bin medians 0.010 hits/s and 33.676743 eu/s and equal weights reproduced AAI. Direct slicing of three bins on each side reproduced signed shifts and 127 flags at 3.327203 index units. S10 contributes 42 flags. Adjacent flags overlap, short final bins inflate rates and the method needs future observations. There is no physical damage percentage, localization, aircraft measurement or useful-life estimate.

## Limits of verification

All 67 selected Phase 2 and 3 outputs matched byte-for-byte on replay, including intermediate tables and model files. Phase 3 used the validated Phase 2 inputs. Independent code did not separately implement every solver or rederive article measurements, ancillary calibration, every narrative statement or all Phase 1 plot pixels. The archive MD5 and tube ledger were unavailable. These limits remain release disclosures.
