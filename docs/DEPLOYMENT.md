# Zero-cost deployment review • 27 December 2026

The owner authorized publication to [kimoumy-prog/CFRP-Research-Lab](https://github.com/kimoumy-prog/CFRP-Research-Lab). [GitHub Pages](https://kimoumy-prog.github.io/CFRP-Research-Lab/) serves the root of the separate gh-pages branch over HTTPS. The Python service stays local. No paid feature, card, free trial or subscription was used.

| Choice | Capabilities and constraints | Decision |
|---|---|---|
| Local Windows workstation | Launch-CFRP-Lab.cmd serves React, the complete FastAPI API, a disposable SQLite index and the original workflows on loopback. Requires local experimental files. | Full reference platform at zero incremental hosting cost |
| [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) | Static HTML, JS and assets from a public repository on GitHub Free. [Limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) include 1 GB published site and soft 100 GB monthly bandwidth. No Python process. | Preferred public demonstration after permission. Check current account and quotas first |
| [Render Free](https://render.com/docs/free) | Can run a web service. Inactivity, quota limits and ephemeral storage affect SQLite. A packaged read-only index or regeneration would require transferring more records, new access policy, resource tests and disclosure approval. | No deployment. Cannot promise always-on or persistent storage. Reject any card request |
| [Hugging Face Spaces](https://huggingface.co/docs/hub/spaces-overview) | Default CPU compute has no hourly cost but current creation rules for compute Spaces require paid eligibility. Ephemeral disk. | Excluded under the budget constraint |

No verified offer here guarantees a permanent, fully functional public Python and SQLite service without billing conditions. A static frontend cannot privately fetch from a visitor's local Python service. Never expose the loopback API via a tunnel. The full local platform remains unchanged in scope.

## Offline rehearsal

Use the Pages ZIP in release, extract it to an empty directory and run the following from that directory.

```powershell
python -m http.server 8080 --bind 127.0.0.1
```

Open http://127.0.0.1:8080/. The demo requires HTTP, with relative asset paths compatible with a GitHub project subdirectory. Its CSV is the complete capped sample. It does not export the current filter. Its event and anomaly views use 6104 rows. Monitoring uses all 5147 recorded windows. The 19 intervals remain separate. Summary totals include all original detections. No API token or Python calculation is required during viewing.

## Rebuild and release gate

From the extracted source archive, copy public-snapshot to web/demo-data before running npm --prefix web run demo. From the private scientific workspace regenerate with python -m src.demo_export in a clean build tree. Run python verify_public.py to inspect the artifact set and package web/pages. Verify SHA256.json. The local browser test uses the full scientific environment and an isolated static server at /pages/. The manual GitHub Actions workflow only checks builds from the staged snapshot. It has no deploy or upload step. Running it remotely requires permission.

After explicit authorization and provenance confirmation, the contents of the Pages ZIP alone can form a dedicated static branch with index.html and .nojekyll at its root. Select that branch and root as the Pages source. Do not push the working tree. Keep the reviewed source archive separate. Verify the public address, credits, diagrams and browser console after any future approved deployment. Remove the site or revert to a prior reviewed static artifact if a release fails.
