# Experimental Acoustic Activity Index

For each marker-local bin let r be hits per recorded second and e be instrument energy per recorded second. References r₀ = 0.010 hits/s and e₀ ≈ 33.676743 eu/s are pooled medians over 1485 active bins. Equal bin weighting limits domination by large bursts but long acquisitions still contribute more bins.

**AAI = 0.5 log₂(1 + r/r₀) + 0.5 log₂(1 + e/e₀)**

This dimensionless score balances occurrence and intensity with logarithmic compression. It equals 1 at both medians, 0 in an empty bin and has no upper bound. Energy flux already contains a rate contribution, so the terms are dependent. Empty periods may include idle instrumentation. AAI is a retrospective acoustic summary without a healthy baseline, damage calibration or failure probability.

The [monitor table](phase3/v1/monitor.csv) keeps 5147 bins, cumulative energy, trailing five-bin median with partial startup, mean anomaly scores and per-bin hit fractions A/B/C. The fractions and scores are undefined when a bin has no hits. Shifting the rate weight to 0.25 and 0.75 yields active-bin rank correlations with the reference of 0.995 and 0.994. These compare rankings, without quantifying physical uncertainty. The largest index, 17.08 in S15, covers only 62.01 seconds. Check span and unusually energetic records before comparing with full bins.

Offline change candidates use the signed difference of the next three-bin median including the current bin and the previous three-bin median. Both sides must be complete within a single interval. The cutoff is the larger of one index unit and the pooled 97.5th percentile of absolute differences, here 3.3272. There are 127 candidate boundaries including 42 in S10. Overlapping windows can flag a single transition repeatedly. Counts depend on the chosen percentile and do not estimate a number of physical events.

For prospective testing, freeze a baseline from documented reference runs, check thresholds and dead time, require a full exposure policy and measure false alarms on independent acquisitions. The current detector requires two subsequent bins. Review the [index](phase3/v1/index.svg) and [candidate shifts](phase3/v1/changes.svg) separately.
