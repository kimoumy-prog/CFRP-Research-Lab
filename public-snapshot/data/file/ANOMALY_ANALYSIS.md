# Review of unusual observations

Isolation Forest (64 trees, negative score_samples), maximum absolute robust z-score (log features, median and 1.4826 MAD), and LOF (25 neighbors, negative outlier factor reversed) are oriented toward larger scores for unusual observations. Each votes at its own empirical 99th percentile including ties. The two-vote screen is a review budget. Neither a percentile nor a contamination setting estimates physical defect prevalence.

| Sample | At least two votes | With status |
|---|---:|---:|
| 6104 capped interval hits | 52 | 51 |
| 1485 active windows | 5 | 4 |

The selected hits have median amplitude 99761.60 µV, duration 17266.55 µs and energy about 114 million eu. Other sampled hits have medians 1124.95 µV, 33.4 µs and 1836 eu. The first median lies at the observed amplitude ceiling. Check clipping, code semantics, coupling, fixture noise and original transients before considering intense physical emissions. In the window screen, selected bins have median 17.065 hits/s against 0.010 elsewhere.

LOF is transductive on each design. Capping limits neighborhood cost but changes local density and can miss rare populations. The population pass scores every hit with forest and robust methods. [Review queue](phase3/v1/review.csv) retains the union of all 316 flagged hits and top 50 per score per processing chunk. Chunk ranks are screening aids with unequal inclusion rates. Use source and SetID to retrieve records. [Sample votes](phase3/v1/event_sample.csv) contain all three scores.

Mean hit forest score across populated bins was 0.452 at shift candidates versus 0.459 elsewhere. Its rank correlation with activity was −0.283. High activity and statistical rarity need separate review. Compare [score distributions](phase3/v1/scores.svg) and [inspection](phase3/v1/inspection.svg).
