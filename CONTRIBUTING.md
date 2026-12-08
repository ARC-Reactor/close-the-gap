# Contributing

This repo is shared by two builders, but others are welcome to fork it for their own pair.

- **Build notes and photos:** add them under `hardware/<build>/` and fill in `measurements.md`.
- **Logs:** append rows to `logs/station-log.csv` after each sked (UTC times).
- **Fixes to docs or parts:** open a pull request. If you change a price in `parts/parts-list.csv`, update `price_status` and the totals in `parts/README.md`.
- **Code:** keep `firmware/` MicroPython-only and `software/` standard Python 3; note any new dependency in that folder's `requirements.txt`.
- **Privacy:** use `N0CALL` in examples; don't commit exact home coordinates or personal details about minors.
