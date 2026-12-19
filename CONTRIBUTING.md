# Contributing
PRs welcome for verified official part links, exact SKUs, engineering corrections, working integration adapters and reproducible CAD test reports.

For new index rows use the existing CSV schema. Use `SOURCE_ONLY` / `NO` until a direct CAD source has been verified. Include manufacturer, exact product page, variant, date and supporting drawing/CAD URL in your PR description. Do not upload proprietary vendor STEP files without permission.

Run `python3 tools/validate_library.py` and `python3 -m unittest discover -s tests -v` before contributing. No fabricated specs, season rules or CAD capabilities. See `SECURITY.md`.
