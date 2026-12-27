# Local research architecture

The browser and API share an origin at http://127.0.0.1:8741. The Windows launcher starts Uvicorn, waits for the summary and opens the default browser. FastAPI accepts loopback hostnames and serves the Vite production build. There is no remote service, telemetry integration, write API, model training at startup or externally hosted font. External publication links open only when selected. The service is intended for a trusted local workstation. Keep it off shared networks.

## Evidence flow

| Resource | Source | Interpretation |
|---|---|---|
| /api/summary | Phase 2 sessions, Phase 3 monitor, population, sample, variance | Hit coverage, acquisition counts, signature totals, empirical review agreement |
| /api/events/{session} | Phase 1 CSV.gz via a disposable SQLite index | 30 ordered rows, exact count, 32 log-spaced histogram bins. Export streams filtered rows in 2000-row blocks |
| /api/hit/{session}/{key} | Indexed hit and optional event_sample row | Resolve the exact filename through the interval. SetID alone is insufficient |
| /api/map | event_sample joined by original row order to event_umap | Only capped-sample coordinates and point metadata. PCA and UMAP use the same observations |
| /api/models/{level} | v1 axes, models, folds, sensitivity | Model outputs read without deserializing executable joblib artifacts |
| /api/review | event_sample or review | Up to 100 ranked observations per filter. Review queue includes chunk extremes and nonzero status |
| /api/monitor/{session} | v1 monitor | One interval at a time. Start and end times are database seconds |
| /api/file/{path} | Allowlist of existing reports, graphics, tables and metadata | Read-only research library. Raw files and executable bundles are outside this route |

The index builder reads 40000 rows at a time, checks the source, assigns marker-bounded session keys, validates all 19 counts and replaces only its own cache on success. Changing export timestamps or the session ledger triggers a rebuild on restart. After manually changing the schema, invalidate the derived .cache/lab-v1.sqlite while the server is stopped. Never change Data/raw. Recheck Phase 3 manifests after any scientific rerun. Restart to refresh cached frames and histograms.

The React client uses TypeScript, Tailwind, Motion, ECharts and React Three Fiber. Scene, chart and Markdown code use dynamic imports. Still scenes render on demand. Controls rotate and zoom the camera. The procedural aircraft, chamber, helices and laminate are authored in web/Scene.tsx. Flat diagrams substitute in 2D mode. They simplify geometry and omit the animated inspection sequence. The header mark is original SVG. Manrope and IBM Plex Mono are supplied locally through Fontsource. The lockfile records third-party package versions.

## Scientific boundaries

The material atlas uses an illustrative three-ply example. The rig represents two wound layers, with crossing strands to illustrate winding paths. Signed stacking order and relative dimensions are schematic. The 20 mm value belongs to the mandrel. The chamber aircraft has no experimental role. The replay cursor follows recorded bins using elapsed browser time scaled by the speed setting. It exposes complete retrospective bin statistics, including future-dependent change candidates. No waveform, stress field or local damage map is synthesized.

The project can support research comparing inspection observations to acoustic activity after alignment with machine logs. Independent specimen identities, fault-code semantics, exposure, calibration and physical inspection outcomes are still required for any condition-based maintenance study.
