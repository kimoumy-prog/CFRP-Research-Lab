# Grouped robustness

[Hit folds](phase3/v1/event_folds.csv) and [window folds](phase3/v1/window_folds.csv) each cover 19 leave-one-interval-out and 17 leave-one-database-out evaluations. The fixed descriptor lists and log transform require no fitted parameters. Each fold fits scaling and three centers only on its training rows. Test rows are assigned without adaptation. Distances are Euclidean in that fold's standardized space.

| Design and excluded unit | Median training distance | Median held distance | Held interquartile range |
|---|---:|---:|---:|
| Hits, interval | 1.427 | 1.390 | 1.278–1.751 |
| Hits, database | 1.426 | 1.391 | 1.318–1.559 |
| Windows, interval | 1.089 | 1.257 | 1.052–1.447 |
| Windows, database | 1.089 | 1.183 | 1.064–1.370 |

Each group has equal weight in the summary. The IQR describes dispersion across dependent experiments. Overlapping training sets and unknown specimen overlap preclude independent confidence bounds. Held distance can be lower for homogeneous groups. Within-held silhouette can be undefined for a single assigned group. Agreement compares held assignments to the retrospective all-group partition for groups with at least 30 rows. That reference sees held observations, so this ARI is a perturbation diagnostic only. The held distance uses no such reference. These validation results apply to K-means, not to production performance of every exploratory method.

Event k=3 seed ARI against 37 is 0.995 for both 71 and 113. Changing the scale has a larger effect. ARI versus standardized log features is 0.690 for robust scaling, 0.067 without logarithms, 0.855 without energy, 0.638 fitting only zero-status hits, and 0.948 excluding the training energy tail at P99.9. All rows are reassigned for these comparisons. Window equivalents are 0.370, 0.002, 0.922, 0.976 and 0.998. Windows in the zero-status fit contain no flagged hits. Linear units can isolate extremes and inflate internal separation.

A separate three-pass MiniBatch comparison fits scaling, then centers, then cross-tabulates predictions for every hit. Training on all versus zero-status hits gives ARI 0.872 across the population. This comparison also depends on batch order and the small initial interval. See [population](phase3/population.csv), [event sensitivity](phase3/v1/event_sensitivity.csv) and [window sensitivity](phase3/v1/window_sensitivity.csv).
