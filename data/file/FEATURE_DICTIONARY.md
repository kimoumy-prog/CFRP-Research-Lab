# Acoustic feature dictionary

Source of units and scaling is ae_fieldinfo and view_ae_data in the [schema inventory](metadata.json). SetType 2 identifies channel hits. ParamID selects ae_params. All files agree on field units and 10 MHz clock. The Phase 1 [reader comparison](DATASET_AUDIT.md) checks eight fields on the first hit per file. Definitions follow conventional AE usage and the [Vallen reader](https://pyvallenae.readthedocs.io/en/stable/generated/io/vallenae.io.HitRecord.html). Hardware accuracy and firmware-specific gates remain unverified.

| Hit field | Meaning and conversion | Observed range or qualification |
|---|---|---|
| source, SetID | Exact database and integer row key | Unique together, no physical event ID |
| time_s | Relative hit timestamp, ticks × 10⁻⁷ s | 0.118–516283.757 across separate clocks |
| channel | Chan, acquisition input | 1 only |
| threshold_uV | Thr × ADC_µV, trigger level | 500.825–1000.128 µV |
| amplitude_uV | Amp × ADC_µV, peak magnitude | 502.347–99761.598 µV |
| rise_us | RiseT × 0.1 µs, onset to peak | 0.1–63306.9 µs |
| duration_us | Dur × 0.1 µs, hit extent under detection logic | 0.1–104857.6 µs |
| Counts | Instrument threshold crossings within a hit | 0–17508, verify zero cases and counting polarity |
| energy_eu | Eny × ADC_TE, instrument energy descriptor | 53.017–9.356 billion eu, no joule or fracture-energy calibration |
| strength_nVs | SS × ADC_SS, integrated rectified signal descriptor | 4.476–2147281.288 nV·s |
| rms_uV | RMS × 0.0065536 × ADC_µV, root mean square level | 9.817–253.368 µV, integration gate needs confirmation |
| Status | Instrument code | 0, 16, 17, 272, 273, retain without decoding |
| TRAI | Transient index | Includes zero, no matched sample file |
| PCTD, PCTA, pa0_mV | Auxiliary counters and PA0 × PA0_mV | Entirely null on hits. Other rows show zero counter extrema and ±0.3125 mV bounds without load calibration |

There are no peak, centroid or spectral frequency columns. Counts divided by duration would describe a crossing density influenced by threshold and segmentation. It cannot recover a spectrum. No sampled transient vectors or TRADB are present. The timestamp clock is separate from waveform sampling. FFT and wavelet analysis of the elastic waveform require matched transient samples, sampling frequency, filters, trigger alignment and calibration. Window totals describe activity on another time scale.
