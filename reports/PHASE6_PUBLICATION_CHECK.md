# Phase 6 • v1.0.0 publication check

**Publication resumed.** Following the initial identity mismatch, local GitHub CLI verified the authorized user kimoumy-prog. The [repository](https://github.com/kimoumy-prog/CFRP-Research-Lab) is public and GitHub recognizes Apache-2.0. The [client check](https://github.com/kimoumy-prog/CFRP-Research-Lab/actions/runs/52139377727) and [Pages deployment](https://github.com/kimoumy-prog/CFRP-Research-Lab/actions/runs/52139345999) succeeded. No paid resources were requested.

## Provenance

Downloaded [AE_R05_proportional.rar](https://zenodo.org/records/14776947/files/AE_R05_proportional.rar?download=1) from the [Zenodo v1 record](https://zenodo.org/records/14776947) into the ignored cache. Published and measured MD5 both equal b7746a09435b3f4c4fcae285a5366563. Locally measured archive SHA-256 is 4b19d570cc4fe473bb61af84722f4222f707f3a47d67d87b6ff9ea6a2c740611. The latter is recorded here as an independent local reference. The repository publishes MD5.

The streamed archive member check verified all 17 PRIDB files and one VAEX against the byte counts and SHA-256 values of the current raw files and the original inventory. This establishes membership in the reported archive, including the ambiguous 1_45_1 recording. It does not establish physical specimen identity or phase assignment. The upstream CC0 dedication remains distinct from the article's CC BY 4.0 terms and the project's Apache-2.0 software license.

## Local checks

- All 63 tests passed in 82.46 seconds. pip check succeeded. Independent reconstruction reproduced 1084751 hits, signature totals 450498 / 611797 / 22456 and 127 shift candidates.
- npm audit reported zero findings across 288 dependency entries. pip-audit retained [CVE-2026-137940](https://github.com/advisories/GHSA-rr9w-vmjp-9cg9) in Pillow 13.0.0. The advisory lists no patched release. Keep untrusted image processing out of the scientific environment. The static site does not execute Python. No unsupported dependency substitution was made.
- TypeScript and both Vite builds passed with large lazy-chunk warnings. Edge 159.0.4402.78 passed the local API and static test suites. A static run timed out at library loading during overlapping build activity. A subsequent isolated Edge run passed. Firefox 162.0.1 passed static 2D navigation. No hosted browser or remote workflow result is claimed.
- The manual read-only workflow verifies both builds. GitHub Pages deploys separately from gh-pages. The production API and raw files remain local.

## Public browser verification

The [deployed HTTPS site](https://kimoumy-prog.github.io/CFRP-Research-Lab/) passed the nine-view Edge 159.0.4402.78 suite, including sample CSV, event inspection, playback controls, graphics presets, presentation, fullscreen and the mobile viewport. Firefox 162.0.1 passed the 2D navigation smoke test. No HTTP error or live API call was reported by the browser checks. See [public overview](../docs/public-screenshots/overview.png) and [mobile viewport](../docs/public-screenshots/mobile.png).
