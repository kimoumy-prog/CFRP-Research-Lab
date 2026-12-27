# Security policy

The candidate is intended for a single trusted workstation. Bind Uvicorn to loopback only. Do not expose the Python server through GitHub Pages, port forwarding or a shared network. The static package requires no Python execution. A repository owner should enable private vulnerability reporting before publication. Report suspected exposures privately through that channel. If unavailable, request a private contact without posting sensitive details.

Verify SHA-256 inventories against a trusted copy before running analysis. Only deserialize locally produced joblib files from trusted sources. Do not upload credentials, traces with user paths, unredacted notebooks or experimental databases to issues. Rotate any exposed credentials before rewriting history. Check pip-audit and npm audit before each build. Review dependencies and license changes before accepting a new lock.

No authentication or internet-facing availability guarantees are provided. The local API restricts hosts, cross-origin access, query length, concurrency, query fields, result pages and file types. CSV streaming still permits an entire selected acquisition. Pixel processing on untrusted files is outside scope. See reports/FINAL_TECHNICAL_AUDIT.md for current exceptions.
