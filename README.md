# CFRP Research Lab

[Download the scientific and technical guide (French, PDF, 17 pages)](https://raw.githubusercontent.com/kimoumy-prog/CFRP-Research-Lab/main/docs/CFRP_Research_Lab_Maitrise_Scientifique.pdf)

**v1.1.0 · Aerospace materials research · Apache-2.0 original code**

[Open the interactive demo](https://kimoumy-prog.github.io/CFRP-Research-Lab/) · [Download v1.1.0](https://github.com/kimoumy-prog/CFRP-Research-Lab/releases/tag/v1.1.0) · [Source repository](https://github.com/kimoumy-prog/CFRP-Research-Lab) · [Build checks](https://github.com/kimoumy-prog/CFRP-Research-Lab/actions)

Explore acoustic emissions from multiaxial fatigue experiments on filament-wound carbon-fiber tubes. Follow a point in a projection back to a database record, compare acquisitions and examine the evidence behind unusual observations.

[Scientific audit](reports/FINAL_SCIENTIFIC_AUDIT.md) · [Reproducibility](reports/REPRODUCIBILITY_REPORT.md) · [Release status](reports/PUBLICATION_READINESS.md) · [User guide (FR)](docs/USER_GUIDE.md) · [Hosting](docs/DEPLOYMENT.md)

![Local overview with the procedural tube, measured hit totals and signature distribution](docs/screenshots/overview.png)

**Graphite & Copper** opens with a three-shot sequence that moves from the aircraft to the composite tube and its individual plies. [Opening frame](docs/public-screenshots/intro.png) · [Interactive charts](docs/public-screenshots/signatures.png) · [Mobile view](docs/public-screenshots/mobile.png)

## Abstract

We analyzed 1,084,751 channel hits from 17 Vallen databases spanning 19 marker-bounded acquisition intervals. Independent reconstruction from raw acquisition tables checked calibrated descriptors against the local exports. A capped sample of 6,104 hits supported dimensionality reduction and unsupervised comparison. Three reference groups describe recurrent acoustic signatures. Rolling statistics and a dimensionless activity index summarize 5,147 recorded windows. Instrument status, unequal exposure and unknown specimen overlap limit physical interpretation. The aircraft and material scenes are educational illustrations. All measurements come from laboratory tubes.

## Choose an edition

| Capability | Local FastAPI laboratory | Static Pages demonstration |
|---|---|---|
| Interactive 3D, presentation and reports | Yes | Yes |
| Keyed event exploration | All hits, server pagination | Capped sample only |
| CSV | Full filtered interval | All 6,104 sampled records |
| PCA and UMAP | Sample projections | Same precomputed coordinates |
| Review | Sample votes plus population review queue | Sample rankings |
| Recorded monitoring | All 19 intervals | All 19 intervals |
| Calculations | Offline scientific scripts and local queries | Browser filtering of precomputed results |

The [public demo](https://kimoumy-prog.github.io/CFRP-Research-Lab/) runs entirely in the browser using precomputed results. For the full laboratory on a prepared Windows installation, double-click [Launch-CFRP-Lab.cmd](Launch-CFRP-Lab.cmd). Keep the console open and visit http://127.0.0.1:8741. Use Ctrl+C to stop. No subscription, GPU or cloud API is required.

## Screenshots

| Inspect the experimental setup | Review sampled signatures |
|---|---|
| ![Rig](docs/screenshots/rig.png) | ![UMAP](docs/screenshots/signatures.png) |
| ![Event review](docs/screenshots/inspection.png) | ![Recorded replay](docs/screenshots/replay.png) |

[All local views](docs/VALIDATION.md) · [Static demonstration](docs/static-screenshots/overview.png) · [Mobile layout](docs/static-screenshots/mobile.png)

## Architecture

```mermaid
flowchart LR
    R[Read-only PRIDB files] --> H[Calibrated hits]
    H --> I[Indexed SQLite cache]
    H --> W[Marker-bounded windows]
    H --> S[Capped sample]
    S --> M[PCA, UMAP, clustering and anomaly fits]
    M --> P[Versioned review outputs]
    W --> P
    I --> A[Loopback FastAPI]
    P --> A
    A --> U[React, ECharts and Three.js]
    P --> E[Approved subset export]
    E --> G[Static browser demo]
```

The API resolves records by acquisition and SetID. The original key combines exact source filename and SetID. The Python process caches filtered histograms and returns 30 hits per page from SQLite. The public snapshot has no database connection. See [architecture and evidence routes](docs/ARCHITECTURE.md).

## Methods and results

| Observation | Result | Interpretation |
|---|---:|---|
| Recorded windows with at least one hit | 1,485 of 5,147 | Empty bins remain in replay |
| S10 population / sample share | 59.17% / 6.55% | Interval capping changes prevalence |
| Two-component PCA | 86.30% hits, 79.39% active bins | Standardized log features |
| Signature A / B / C | 450,498 / 611,797 / 22,456 | Three-center descriptive partition |
| Two-detector agreement | 52 sample hits, 51 with status | Inspect electronics and signal ceilings |
| Candidate activity shifts | 127 | Overlapping offline comparisons |

The comparison includes K-means, MiniBatch K-means, Gaussian mixtures, HDBSCAN, Isolation Forest, LOF and robust deviations. Models are checked across seeds, transformations, interval exclusions and database exclusions. The sample cap limits dominance. Separate training-only scaling in holdouts limits leakage. UMAP separation cannot validate a physical class.

[Protocol](reports/EXPERIMENTAL_PROTOCOL.md) · [Feature dictionary](reports/FEATURE_DICTIONARY.md) · [Model comparison](reports/MODEL_COMPARISON.md) · [Bias and stability](reports/ROBUSTNESS_VALIDATION.md) · [AAI definition](reports/ACOUSTIC_ACTIVITY_INDEX.md)

## Reproduce the static demo

The release source archive includes public-snapshot. An extracted Pages ZIP can also be served directly using the [deployment guide](docs/DEPLOYMENT.md). To rebuild from source with Node 24.19.0, npm and Python 3.12 in PowerShell, start from a clean directory.

```powershell
Copy-Item public-snapshot web/demo-data -Recurse
npm --prefix web ci
npm --prefix web run demo
python verify_public.py
python -m http.server 8080 --bind 127.0.0.1 --directory web/pages
```

Open http://127.0.0.1:8080. In the private workspace web/demo-data is generated locally instead. No credentials are needed to run the site.

## Reproduce the full laboratory

Use a separate Windows working copy and Python 3.12. Obtain AE_R05_proportional.rar independently from the [Zenodo record](https://zenodo.org/records/14776947). Keep the archive in .cache and put its 18 original files under Data/raw. Phase 6 verified the archive MD5 against Zenodo and the SHA-256 of every member against the local baseline. The source bundle excludes raw files, complete calibrated hit tables, model binaries and generated notebooks. A mismatch is a stop condition for reproducing this exact study.

```powershell
py -3.12 -m venv .venv
$python = ".\.venv\Scripts\python.exe"
& $python -m pip install --upgrade pip==26.3.1
& $python -m pip install -r requirements-v1.txt
& $python -m pip check
& $python -m src.verify_zenodo
$env:OPENBLAS_NUM_THREADS="1"
$env:OMP_NUM_THREADS="1"
& $python -m src.inspect_dataset
& $python -m src.preprocessing
& $python -m src.ancillary
& $python -m src.figures
& $python -m src.phase2
& $python -m src.phase3
& $python -m src.phase3_audit
& $python -m src.phase3_context
& $python -m src.independent_audit
& $python -m src.demo_export
& $python -m pytest tests -q
```

Use the Node installation from the Python environment if Node is absent from PATH.

```powershell
$env:PATH="$PWD\.venv\Lib\site-packages\nodejs_wheel;$env:PATH"
$npm = ".venv/Lib/site-packages/nodejs_wheel/lib/node_modules/npm/bin/npm-cli.js"
node $npm --prefix web ci
node $npm --prefix web run build
node $npm --prefix web run demo
& $python browser_check.py
& $python browser_check.py --static
& $python browser_check.py --public
& $python -m src.launch_lab
```

Edge is required for the default browser checks. Firefox checks use the optional Playwright browser installation and --static --firefox. The first run builds an approximately 183 MB SQLite cache. Scientific playback is retrospective. Use the [reproduction record](reports/REPRODUCIBILITY_REPORT.md) for independent checks and toolchain limits.

## Interpretation and safety

A hit is a thresholded instrument observation. One channel cannot localize damage. The local records lack verified specimen IDs, fatigue-cycle alignment and independent damage outcomes. The system cannot estimate remaining useful life, prescribe maintenance or certify an aircraft. Do not expose the development API publicly. Review [SECURITY.md](SECURITY.md) and the [technical audit](reports/FINAL_TECHNICAL_AUDIT.md) before use.

## Citation and rights

- S. Duda (2025), [Fatigue behavior of CFRP thin-walled tubes](https://doi.org/10.5281/zenodo.14776947), Zenodo v1, CC0 1.0.
- S. Duda, M. Smolnicki, P. Zielonka, P. Stabla and G. Lesiuk (2025), [Multiaxial Fatigue Behavior of CFRP Thin-Walled Tubes](https://doi.org/10.3390/polym17192701), Polymers 17, 2701, CC BY 4.0.

[CITATION.cff](CITATION.cff) · [Apache-2.0](LICENSE) · [Data rights](DATA_LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md) · [Contributing](CONTRIBUTING.md) · [Change log](CHANGELOG.md) · [Project history](PROJECT_PROGRESS.md)
