# Scientific foundations and evidence limits

## Experiment and literature

[Duda's Zenodo record](https://zenodo.org/records/14776947) describes multiaxial fatigue experiments on thin-walled CFRP tubes across phase conditions. Its CC0 dedication covers the deposited data. Cite the dataset separately from the paper. The archive name suggests proportional loading at R = 0.5, consistent with the study design. This is a working archive-level interpretation only. In particular, the 1_45_1 suffix needs author clarification before assignment to any phase group.

[Duda et al., Polymers 17, 2701 (2025)](https://doi.org/10.3390/polym17192701) describe axial–torsional fatigue at 6 Hz with multiple load ratios and phase offsets, a VS150-M sensor, coupling checks, stiffness evolution and cumulative acoustic counts. These details motivate examining temporal activity alongside mechanical response. The paper's nominal frequency cannot establish continuous cycling across pauses, pre-test activity or machine stops. Published stiffness curves lack a verified link to local SetIDs. The paper's cumulative counts and this audit's cumulative hit numbers require a definition check before comparison.

[Saeedifar and Zarouchas, Composites Part B 195, 108039 (2020)](https://www.sciencedirect.com/science/article/pii/S1359836819365096) distinguish initiation detection, source identification, localization and prognosis. Each requires distinct validation. A single channel can register elastic transients from the laminate, fixtures or noise. Coupling, geometry, propagation and detection settings influence the recorded features. Matrix cracking, interface debonding, delamination and fibre fracture remain hypotheses. No amplitude interval has been assigned a mechanism.

## Measurement interpretation

The official [PriDatabase API](https://pyvallenae.readthedocs.io/en/stable/generated/io/vallenae.io.PriDatabase.html) documents read-only access and hit iteration. The [HitRecord reference](https://pyvallenae.readthedocs.io/en/stable/generated/io/vallenae.io.HitRecord.html) and embedded ae_fieldinfo guide unit checks. The loader uses SQLite view units, converting µV to V and µs to s only for vallenae comparisons. Counts inside a hit, channel hits and independent mechanical events are distinct quantities.

A lower threshold admits smaller transients and can change hit segmentation. The difference in file 08 therefore confounds any simple before/after damage interpretation. A future sensitivity analysis could apply a common amplitude floor to the exported hits while retaining threshold strata. It cannot recover missed signals or reconstruct triggering. Verify flags, saturation, background noise and acquisition uptime first.

## What would establish a damage relationship?

Obtain a source-to-test-to-specimen ledger with lay-up, geometry, load amplitudes, phase, R, actual cycle counters, time synchronization, run-outs and failure criteria. Match each acquisition interval to the machine log using shared markers. Validate alignment at multiple points around interruptions. Compare AE summaries with independently measured axial and torsional stiffness, microscopy, ultrasonic inspection or other documented observations with known timing and uncertainty.

Keep all files, segments and windows from one specimen together. Group further by campaign or batch when dependence is plausible. Withhold comparisons requiring independent replicates until those groups are known. No leakage-safe evaluation, remaining-life claim or aircraft deployment follows from this audit. Transfer to aircraft structures would require separate evidence on geometry, environmental conditions, loading spectra, installation and reliability.
