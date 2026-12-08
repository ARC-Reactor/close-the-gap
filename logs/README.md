# Logs

Log every on-air attempt in [station-log.csv](station-log.csv), including failures. The failures are where most of the learning shows up.

- Use **UTC** for date and time so both logs line up with aprs.fi, wsprnet and the Reverse Beacon Network.
- One row per attempt. `result` is a short outcome ("two-way, 5/9 both ways", "no copy", "heard but not worked").
- Each of you logs your own side. Commit after each sked so the history shows progress.
- Put NanoVNA sweeps, tinySA captures and screenshots in `hardware/<build>/` and mention the filename in `notes`.

Columns: `date_utc, time_utc, phase, band, frequency_mhz, mode, from_call, to_call, power_w, report_sent, report_received, result, notes`.
