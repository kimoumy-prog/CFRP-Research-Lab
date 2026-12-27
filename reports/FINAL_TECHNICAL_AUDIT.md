# Technical audit • v1.0.0

## Tests and performance

Windows, Python 3.12, Node 24.19.0, npm lock, Vite 7.3.8. The isolated environment resolved 139 installed distributions including pip, identical to the corrected reference list. Both pip checks passed. npm ci installed 212 packages in a clean directory. The code and demo passed TypeScript compilation and Vite production builds. The large chart and scene chunk warnings remain. The existing environment was used for production bundling.

All 63 Python cases passed in the fresh environment in 133.69 s. This includes 50 science and integrity cases, 10 API cases and 3 release checks. API coverage includes KPI counts, keyed samples, acquisition boundaries, status filters, CSV headers, pagination, model tables and refusal of unsupported fields, identifiers, methods, hosts and origins.

An observed cold S10 histogram plus first page took 1.944 s. Fetching the next page with the cached histogram took about 5 ms on this workstation. These figures are single local measurements. Cache creation is a separate preprocessing task. No public throughput guarantee or concurrent-load certification follows.

Edge 159.0.4402.78 passed browser_check.py on FastAPI and on the static site served at a nested path. Both covered nine modules, downloadable CSV, keyed inspection, UMAP switching, interval selection, replay, presets, fullscreen, chapter navigation, reduced motion and mobile layout checks. A race between the automatic intro end and the browser test was corrected by invoking skip only while present. Firefox 162.0.1 passed a separate static navigation smoke test in 2D. See [local captures](../docs/screenshots/) and [static captures](../docs/static-screenshots/). No physical phone or Safari testing. Keyboard users can inspect the first 100 matching projected rows through the table. Full keyboard chart equivalence and assistive technology certification are outstanding.

## Defensive review

- pip-audit on all 139 installed versions returned 13 initial advisory records across pip and Pillow, with duplicate pip identifiers. Upgrading pip 25.0.1 to 26.3.1 removed its findings. A second scan retained [CVE-2026-137940](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9) for Pillow 13.0.0, with no fixed version listed. No application upload path or ImageMath evaluation was identified. Restrict analysis to trusted inputs and recheck before release. No Python runtime is shipped to Pages.
- npm audit returned zero reported vulnerabilities over the lock graph (288 dependencies including optional targets). Advisory coverage is time-dependent. Presence of a package in the inventory does not imply inclusion in the production browser runtime.
- Read-only SQL uses bound values, fixed field and order choices, fixed indexes and acquisition checks. File resolution uses a startup allowlist constrained to the reports root. No request selects an arbitrary filesystem path. No application route writes raw measurements. The local account still owns the files and the index builder writes to .cache. A filesystem ACL is a separate operational control.
- Added bounded numeric IDs, status validation, request length checks, same-origin and host checks, security headers, and a concurrency cap in the launcher. No permissive CORS configuration. The server remains unauthenticated on loopback. CSV exports can be large. Public service deployment would need authorization, resource controls and a separate threat assessment.
- The offline package verifier checks names, counts, common credential patterns, local user paths and archive integrity. Exclusions cover virtual environments, dependencies, caches, setup data, raw measurements and model binaries. This is a targeted scan of release material. No claim is made about secrets in historical commits, excluded private data or formats beyond scanner coverage. No Git history was available here.

## Decision

The subsequent Phase 6 authorization covered the public source and the static artifact. A clean advisory report for the full scientific environment is still unavailable. The local service remains excluded from deployment.
