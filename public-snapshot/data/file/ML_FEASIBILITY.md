# Feasibility before modelling

| Objective | Current evidence and missing reference | Prospective validation |
|---|---|---|
| Clustering | Exploratory descriptors available. Acquisition settings may dominate. No mechanism anchors. | Check cluster stability under block resampling, threshold strata and exclusion of flagged hits as sensitivity only. Compare against independent microscopy. |
| Anomaly detection | Rare hits available. Healthy baselines, noise controls and decoded flags missing. | Establish reference runs and blinded artifact annotations. Measure false alarms per verified exposure and detection delay. |
| Mechanism classification | Unsupported. No time-matched fracture, imaging or controlled source labels. | Independent expert labels with uncertainty and mixed-source allowance. Evaluate per-class recall and macro F1 on unseen specimens. |
| Progression monitoring | Recorded activity can be tracked. Damage calibration requires aligned stiffness or inspection trajectories. | Prospective trailing windows, held-out specimen trajectories, lead time and uncertainty against independent observations. |
| Remaining useful life | Unsupported. Need actual cycles, load histories, endpoints and censoring. | Landmark evaluation using past information only, censored survival calibration and time-dependent Brier scores. Treat run-outs as censored. |

Keep all runs and overlapping windows of each specimen together. Group shared batches when needed. Fit preprocessing, threshold selection and model tuning inside grouped training folds. Reserve independent batches for final evaluation. Never use future maxima, eventual duration or normalized lifetime as inputs. Session tail flags use future data and serve retrospective review only.

Unknown specimen overlap makes even file-held-out scores insufficient for new-specimen generalization. Random hit splits would leak temporally adjacent activity and settings. No model was trained.
