#!/usr/bin/env python3
"""Close the Gap - Phase 4: compare two WSPR beacons using wspr.live data.

Fetches spots of both callsigns on 10 m from the public wspr.live database, saves them
to CSV, and draws three comparison charts:

  1. spots per hour of day (UTC) for each station
  2. distance distribution of spots for each station
  3. SNR difference at receivers that heard both stations in the same 2-minute slot

    python3 analyze.py --calls N0CALL N1CALL --days 14
    python3 analyze.py --calls N0CALL N1CALL --from-csv results/spots.csv

wspr.live rules: max ~20 queries/minute, always filter by time and band, free
non-commercial use only. This script makes one query per run.
Requires: pip install pandas matplotlib requests
"""
import argparse
import io
import os
import sys

import pandas as pd

API = "https://db1.wspr.live/"
BAND_10M = 28  # wspr.live 'band' is the MHz value: 28 = 10 m


def fetch(calls, days, band):
    import requests
    names = ",".join(f"'{c.upper()}'" for c in calls)
    query = (
        "SELECT time, band, tx_sign, tx_loc, rx_sign, rx_loc, distance, snr, power, drift "
        f"FROM wspr.rx WHERE band = {band} AND tx_sign IN ({names}) "
        f"AND time > now() - INTERVAL {int(days)} DAY "
        "ORDER BY time FORMAT CSVWithNames"
    )
    r = requests.get(API, params={"query": query}, timeout=60)
    r.raise_for_status()
    return pd.read_csv(io.StringIO(r.text), parse_dates=["time"])


def summarize(df, calls):
    print(f"{len(df)} spots, {df['time'].min()} to {df['time'].max()} UTC")
    for c in calls:
        d = df[df["tx_sign"] == c]
        if d.empty:
            print(f"  {c}: no spots")
            continue
        print(f"  {c}: {len(d)} spots, {d['rx_sign'].nunique()} receivers, "
              f"median {d['distance'].median():.0f} km, max {d['distance'].max():.0f} km, "
              f"spots >= 805 km (500 mi): {(d['distance'] >= 805).sum()}")


def plot(df, calls, outdir):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    os.makedirs(outdir, exist_ok=True)
    df = df.copy()
    df["hour"] = df["time"].dt.hour

    # 1. Spots per UTC hour
    fig, ax = plt.subplots(figsize=(9, 4))
    counts = df.groupby(["hour", "tx_sign"]).size().unstack(fill_value=0).reindex(range(24), fill_value=0)
    counts = counts.reindex(columns=calls, fill_value=0)
    counts.plot(kind="bar", ax=ax, width=0.8)
    ax.set_xlabel("Hour of day (UTC)")
    ax.set_ylabel("Spots")
    ax.set_title("When is 10 m open from each station?")
    ax.legend(title="Beacon", loc="upper left", bbox_to_anchor=(1.01, 1))
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "spots_by_hour.png"), dpi=150)
    plt.close(fig)

    # 2. Distance distribution
    fig, ax = plt.subplots(figsize=(9, 4))
    bins = [0, 100, 500, 1000, 2000, 4000, 8000, 20000]
    for c in calls:
        d = df.loc[df["tx_sign"] == c, "distance"]
        ax.hist(d, bins=bins, alpha=0.6, label=c)
    ax.set_xscale("log")
    ax.set_xlabel("Distance to receiver (km, log scale)")
    ax.set_ylabel("Spots")
    ax.set_title("How far was each beacon heard?")
    ax.legend(title="Beacon", loc="upper left", bbox_to_anchor=(1.01, 1))
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "distance_distribution.png"), dpi=150)
    plt.close(fig)

    # 3. SNR difference at shared receivers, same transmit slot
    a, b = calls
    pa = df[df["tx_sign"] == a][["time", "rx_sign", "snr"]]
    pb = df[df["tx_sign"] == b][["time", "rx_sign", "snr"]]
    both = pa.merge(pb, on=["time", "rx_sign"], suffixes=(f"_{a}", f"_{b}"))
    if both.empty:
        print("No receiver heard both beacons in the same slot. Try running both beacons "
              "on the same schedule, or loosen the match to the same hour.")
        return
    both["diff"] = both[f"snr_{a}"] - both[f"snr_{b}"]
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.hist(both["diff"], bins=range(int(both["diff"].min()) - 1, int(both["diff"].max()) + 2))
    ax.axvline(both["diff"].median(), linestyle="--")
    ax.set_xlabel(f"SNR({a}) minus SNR({b}) at the same receiver (dB)")
    ax.set_ylabel("Shared spots")
    ax.set_title(f"Median difference {both['diff'].median():+.1f} dB over {len(both)} shared spots "
                 "(adjust for reported power)")
    fig.tight_layout()
    fig.savefig(os.path.join(outdir, "snr_difference.png"), dpi=150)
    plt.close(fig)
    print(f"Shared spots: {len(both)}, median SNR difference {both['diff'].median():+.1f} dB")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--calls", nargs=2, required=True, metavar=("CALL_A", "CALL_B"))
    ap.add_argument("--days", type=int, default=14)
    ap.add_argument("--band", type=int, default=BAND_10M)
    ap.add_argument("--from-csv", help="analyze a saved CSV instead of querying wspr.live")
    ap.add_argument("--out", default="results")
    args = ap.parse_args()
    calls = [c.upper() for c in args.calls]

    if args.from_csv:
        df = pd.read_csv(args.from_csv, parse_dates=["time"])
    else:
        df = fetch(calls, args.days, args.band)
        os.makedirs(args.out, exist_ok=True)
        df.to_csv(os.path.join(args.out, "spots.csv"), index=False)

    if df.empty:
        sys.exit("No spots found. Check the callsigns, the band and that the beacons ran.")
    summarize(df, calls)
    plot(df, calls, args.out)
    print(f"Charts written to {args.out}/")


if __name__ == "__main__":
    main()
