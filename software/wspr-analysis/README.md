# WSPR analysis (Phase 4)

`analyze.py` pulls both beacons' 10 m spots from the free [wspr.live](https://wspr.live) database and draws three charts in `results/`:

| Chart | Question it answers |
| --- | --- |
| `spots_by_hour.png` | What hours is 10 m open from each station? |
| `distance_distribution.png` | How far was each beacon heard? |
| `snr_difference.png` | At receivers that heard both in the same slot, which station is stronger? |

## Run

```bash
pip install -r requirements.txt
python3 analyze.py --calls N0CALL N1CALL --days 14
# re-plot later without querying again:
python3 analyze.py --calls N0CALL N1CALL --from-csv results/spots.csv
```

It also prints a summary per station, including how many spots were 500+ miles away (the Phase 4 pass mark).

## Notes

- Run both beacons on the same schedule so the SNR comparison has shared slots.
- SNR comparisons only mean something after adjusting for the power each beacon reports.
- wspr.live allows about 20 queries a minute and free, non-commercial use only. The script makes one query per run.
- `query.sql` is the raw query if you want to explore in a browser or another tool.
- Commit your best chart to `results/` as the Phase 4 deliverable.
