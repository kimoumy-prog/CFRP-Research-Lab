# Experimental protocol and evidence register

## Published campaign

Szymon Duda, Wrocław University of Science and Technology, deposited [Fatigue behavior of CFRP thin-walled tubes, Zenodo v1, 31 January 2025](https://doi.org/10.5281/zenodo.14776947). The [archive list](https://zenodo.org/records/14776947) distinguishes R005 from R05. AE_R05_proportional.rar has published MD5 b7746a09435b3f4c4fcae285a5366563. The archive itself is absent locally. Phase 1 records the subset identification. Local hashes cannot authenticate original archive membership.

Szymon Duda, Michał Smolnicki, Paweł Zielonka, Paweł Stabla and Grzegorz Lesiuk, [Multiaxial Fatigue Behavior of CFRP Thin-Walled Tubes, Polymers 17, 2701 (2025)](https://doi.org/10.3390/polym17192701), [author record](https://pubmed.ncbi.nlm.nih.gov/41096346/). The following scope is the paper's experimental program (§2, Figures 2–4).

- Wet filament winding on a 20 mm mandrel used PX35 carbon, LY1564 epoxy and Aradur 3474. Image analysis estimated 55% fibre volume. Two layers, 30° orientation and a 1/1 mosaic describe the architecture. See Figure 2 for dimensions. Actual wall thicknesses, gauge dimensions and signed ply order remain unverified locally.
- MTS 809 applied sinusoidal axial force and torque at 6 Hz with equal nominal normal and shear stress amplitudes. Minimum/maximum ratios −1, 0.05 and 0.5 covered 38, 36 and 36 tubes. Phase offsets 0°, 45° and 90° covered 37, 39 and 34 respectively. These are marginal totals over 110 specimens.
- Through-wall decohesion ended a failure test. The run-out limit was two million cycles. The paper reports stiffness evolution and fracture microscopy including matrix damage and kinked fibres. Neither observation supplies a local hit label.
- The authors report Vallen AMSYS-6, a VS150-M piezoelectric sensor (50–600 kHz), hot-glue coupling and pencil-lead checks. Their cumulative count analysis discusses amplitude and frequency filtering. Its curves cannot be reconstructed from hit totals alone.

## Local acquisition

[Session inventory](phase2/sessions.csv) maps exact source and FileID to ordered Resume and Suspend SetIDs, type 5 local date with offset, relative seconds, observed channel and thresholds. S01–S19 are analysis identifiers in inventory order. Join Phase 1 hit files on exact source and SetID between these marker IDs, checking time bounds. The script rejects gaps or overlaps in hit assignment. FileID identifies a database. The VAEX references file 01 only.

All 17 first Resume times equal zero. Files 01 and 15 resume twice, retaining a positive time at second resume. In 15, local timestamps differ by 91 s while the database clock advances 6.0096512 s. Clock offsets cannot be extended across interruptions. Calendar dates span September–October 2022 and February 2023. Dates cannot identify specimens.

Confidence is high for direct keys, marker bounds and channel, low for archive-derived R and phase, unknown for specimen, actual machine exposure, cycles and outcome. The 1_45_1 suffix, later date and distinct threshold warrant separate review. A 45° test is only a hypothesis. No physical test count follows from the 19 intervals.

The [metadata](metadata.json) records per-ParamID calibration. Decompressed setup XML in Data/processed includes enabled AE settings such as CalcGain 34 and DDT 250 in the first setup. Preserve instrument conventions pending firmware documentation. File 08 changes from 60 to 56 dB per setup and measured thresholds. An enabled transient option cannot establish waveform availability.
