# Phase 4 verification • 25 December 2026

The final Windows test run completed 60 tests in 64.81 s. This includes the prior 50 cases, the original SHA-256 inventory checks on 18 source files, Phase 3 artifact checks and 10 new API cases. pip check reported no broken requirements. The production root returned HTTP 200 and the summary passed the launcher's readiness condition. Windows Explorer double-click behavior itself was not automated.

The API tests cover the aggregate counts, two distinct pages in S10, filtered and sorted energy, exact source key inspection, CSV header, invalid requests, PCA linkage, mixture tables, the 51 flagged consensus hits, and cumulative totals and marker limits in all intervals. The S10 first-page query including a histogram took 1.944 seconds in one local observation. The next page with cached bins took about 0.005 seconds. This is not a benchmark across hardware.

TypeScript type checking and Vite 7.3.8 production build succeeded. Vite issued a size warning on the separately loaded chart and 3D modules. Slow initial loading is possible on low-memory devices. Performance and 2D modes are available.

The production browser test passed in Microsoft Edge 159.0.4402.78 on Windows with software WebGL. Playwright opened the real local HTTP app, checked all nine pages at 1440 × 960 and page widths at 390 × 844, switched graphics settings, skipped the introduction, selected a material topic, paged and filtered events, opened evidence, changed projection, played and paused replay and switched to S16. It exercised presentation controls, chapter keys, fullscreen and reduced motion. No uncaught browser exception was recorded. This verifies selected interactions and dimensions on one browser. Physical mobile devices, GPU performance and assistive technology were not independently tested.

## Captures

[Introduction](screenshots/intro.png) · [Overview](screenshots/overview.png) · [Composite explorer](screenshots/composite.png) · [Test rig](screenshots/rig.png) · [Acoustic data](screenshots/events.png) · [Event evidence](screenshots/inspection.png) · [Signatures](screenshots/signatures.png) · [Anomaly review](screenshots/review.png) · [Temporal replay](screenshots/replay.png) · [Validation](screenshots/validation.png) · [Library](screenshots/library.png) · [Presentation](screenshots/presentation.png) · [Mobile layout](screenshots/mobile.png)

The interface operates on recorded hits and exported descriptors. Visual inspection, clustering and offline activity changes do not validate damage labels. Refer to the [architecture](ARCHITECTURE.md) and [data limitations](../reports/DATA_LIMITATIONS.md).
