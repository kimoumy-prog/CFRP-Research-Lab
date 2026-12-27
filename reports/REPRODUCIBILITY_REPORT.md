# Reproduction record

Use Python 3.12 on Windows, pip 26.3.1, requirements-v1.txt and web/package-lock.json. The lock is a tested version snapshot, not a cryptographic wheel lock. Use a disposable working copy with original inputs. The experimental archive is outside the source package. Never overwrite a differing inventory baseline.

1. Compare the 18 local paths, byte sizes and digests to reports/inventory.json. Confirm paths and capitalization. Acquire AE_R05_proportional.rar from Zenodo, verify its digest before extraction and keep it in .cache. Phase 6 ran python -m src.verify_zenodo using Windows tar.exe and matched all 18 members.
2. Follow README.md in sequence. Use one OpenMP and BLAS thread. For a fresh scientific reconstruction, run the Phase 1 export, ancillary and figures scripts first, then Phase 2, then the three Phase 3 modules. This generates model artifacts locally. Never deserialize third-party joblib bundles.
3. Run python -m src.independent_audit. It reads raw tables and model outputs, writing its summary only to .cache/independent.json. Run python -m src.release_replay for isolated numerical and graphic replay. It writes to .cache/audit-replay and records a boolean per file in matches.json. Check that all values are true. It uses Windows peak working set and the original pinned UMAP layout behavior.
4. Recheck the static snapshot using python -m src.demo_export, the frontend build and python verify_public.py. The demo exporter writes only the selected reports, summaries, figure pairs, sample and notices. The package checker rejects unexpected files. Use a fresh output folder. A second build with a different toolchain may produce different asset filenames, PNG metadata or binary serialization.
5. Run python -m pytest tests -q and the browser checks in README.md. Network access is needed for initial package installation and advisory scans only. On a machine without the raw data, use the snapshot-only build workflow instead.

## Observations

The clean Python installation matched the 139 installed distributions after pip correction. The original scientific results were retained. 21 Phase 2 artifacts plus 44 Phase 3 manifest files and two supplementary CSVs were byte-identical on the local numerical replay. All 63 automated cases passed. See [independent results](FINAL_SCIENTIFIC_AUDIT.md) and [runtime checks](FINAL_TECHNICAL_AUDIT.md). No independent hardware validation or portability guarantee is implied.
