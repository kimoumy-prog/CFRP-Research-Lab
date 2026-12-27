# Experimental dataset audit

## Scope and provenance

The local extraction contains 18 files totaling 201,120,695 bytes. All 17 PRIDB databases and one VAEX document have individual SHA-256 hashes and sizes in [inventory.json](inventory.json). All matched on recheck. This tests preservation since inspection. The original RAR was absent, so the [Zenodo record](https://zenodo.org/records/14776947) archive MD5 b7746a09435b3f4c4fcae285a5366563 could not be compared. Archive completeness and correspondence remain unverified.

The VAEX is UTF-8 XML with root Vallen_XML, title VisualAE Setup and a DataSource naming CFRP_R05_01.pridb. It was saved by VisualAE 2022.0809.3 on 14 November 2023 UTC. It supplies configuration, with no separate observation table identified. See [parsed attributes](visualae.json). No waveform database is present. TRAI references do not supply waveform samples.

## Record accounting

[Metadata](metadata.json) retains per-database SQL definitions, table and view counts, file IDs, conversion parameters, units, marker text, time ranges and inter-record intervals. The acquisition setup column declares TEXT but contains zlib-compressed XML bytes. Reading it as BLOB yielded 18 setup documents. Each database passed SQLite quick_check.

| SetType | Interpretation | Rows |
|---|---|---:|
| 1 | Parametric samples | 4,385,500 |
| 2 | AE hits | 1,084,751 |
| 3 | Channel status | 30,803 |
| 4–6 | Marker, time and setup-related rows (57, 19, 19) | 95 |
| All | ae_data | 5,501,149 |

File 14 has no type 3 rows. Only channel 1 produced hits. Cross-sensor comparison and arrival-time localization are unsupported. The 17 files have no verified one-to-one mapping to specimens.

## Variables and quality

The calibrated view joins ae_data.ParamID to ae_params.ID. Raw time uses a 10,000,000 Hz time base and the view multiplies ticks by 1e-7. The first hit in every database was checked against vallenae 0.14.0 in read-only mode for ID, time, channel, amplitude, duration, energy, threshold and rise time. SQLite supplied the full exports. This cross-check verifies reader agreement, without independently calibrating hardware.

| Export | Meaning and units |
|---|---|
| source, SetID, channel, TRAI | Recording, local row key, channel and transient reference |
| time_s | Database relative seconds |
| amplitude_uV, threshold_uV, rms_uV | Peak amplitude, threshold and RMS in µV |
| rise_us, duration_us | Rise time and duration in µs |
| energy_eu, strength_nVs | Instrument energy units and signal strength in nV·s. No conversion to joules |
| Counts, Status | Instrument count and status code. Counts is distinct from hit totals and fatigue cycles |
| PCTD, PCTA, pa0_mV | Parametric fields absent from hits. PA0 is recorded in mV on type 1 |

[Missingness](missing.json) shows complete hit fields except the three parametric columns, entirely null on hits. Recorded PCTD and PCTA extrema are zero. PA0 spans −0.3125 to +0.3125 mV without a verified load calibration. No nonzero cycle counter was found. No hit timestamps repeated or reversed within a file. No repeated full measurement rows were detected within file after excluding SetID and TRAI while retaining time. This does not rule out repeated experiments or multiple hits from one source.

All 316 hits with nonzero Status were retained. Codes 16, 17, 272 and 273 occurred 213, 16, 16 and 71 times respectively. Decode these flags before filtering or interpreting extremes. The [file summary](summary.csv) lists exact filenames, counts, thresholds, gaps and medians.

## Timing and detection sensitivity

Acquisition start markers span September 2022 through February 2023. Files 01 and 15 contain internal suspend/resume pairs. For example, the two dated starts in 01 differ by 248 wall-clock seconds but only 49.0078208 database seconds. The largest within-file hit gap was 115,035.67 s in 02. A gap alone cannot establish acquisition loss or absence of damage. Type 1 intervals reach 5.6178208 s in 01 and 5.3396512 s in 15, with maxima of 1 s elsewhere. No cycles were assigned.

| Source suffix | Hit threshold (µV, rounded) |
|---|---:|
| 01–07 | 1,000.13 |
| 08 | 1,000.13 then 630.22 |
| 09–16 | 630.22 |
| 1_45_1 | 500.82 |

File 08 contains 80 hits at the higher threshold and 35,577 at the lower. Its second setup records a 60 to 56 dB change. The last high-threshold hit and first low-threshold hit occur at 20,784.33 and 22,319.62 s. This brackets the observed transition without assigning an exact switch time. Setup comments alone can describe prior changes, so the plots use each hit's calibrated threshold.

## Results and figures

Hits range from 84 in 02 to 641,799 in 09. File 09 accounts for 59.17% of all observations. Pooled median amplitude is 1,054.93 µV (interquartile range 770.27–1,574.02). Median energy is 1,770.12 eu (897.02–4,559.31). Energy reaches approximately 9.36 billion eu, so the mean is particularly sensitive to extreme observations. These summaries weight hits equally. Different durations, thresholds and unknown loading histories preclude ranking damage by count.

![Hit counts on a logarithmic scale](figures/hit_counts.png)

![Amplitude by threshold](figures/amplitude.png)

![Energy by threshold](figures/energy.png)

Both distributions use 80 logarithmically spaced bins and normalize within threshold. All exported amplitudes and energies were positive.

![Cumulative hits on separate source clocks](figures/temporal_evolution.png)

Each panel uses its own limits and spans first to last hit. Slopes cannot be compared visually without reading both scales. The dashed marker denotes the first hit at the changed threshold.
