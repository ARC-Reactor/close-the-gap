# Phase 4: 10 m WSPR beacon and propagation data

Each of you builds a low-power WSPR beacon for 10 m, where Technicians may use data modes. WSPR sends a two-minute signal carrying your callsign, grid square and power; receiving stations worldwide report it to a public database.

**Pass mark:** each beacon is spotted at least 500 miles away, passes a harmonic check, and you produce one chart comparing your two stations.

Analysis code: [../software/wspr-analysis/](../software/wspr-analysis/).

## Parts (per station)

| Qty | Part | Notes |
| --- | --- | --- |
| 1 | [QRP Labs Ultimate3S (U3S)](https://qrp-labs.com/ultimate3/u3s.html) with the **10 m** low-pass filter | Through-hole only |
| 1 | QRP Labs QLG2 GPS kit | Optional; keeps time and frequency accurate |
| 1 | 5 V DC supply | The U3S runs on 5 V. Never connect 12 V. |
| 1 | BNC panel jack, enclosure | |
| – | 10 m dipole wires (about 8.3 ft per leg) | Added to the Phase 3 balun as a fan dipole |
| 1 | RTL-SDR Blog V4 and WSJT-X | To receive WSPR and report spots |

Alternative: the [TAPR Universal WSPR kit for 10/12 m](https://tapr.org/?p=9782) turns a Raspberry Pi into a beacon.

## Build steps

1. Download the U3S manuals: main board, Si5351A synthesizer module, low-pass filter and operating guide.
2. Build the main board, then the synthesizer module, then the 10 m low-pass filter. Exact toroid turn counts.
3. Build and connect the GPS kit if you have it; otherwise set the clock by hand.
4. Configure: callsign, 4-character grid square (look yours up), power in dBm, WSPR mode, 10 m WSPR frequency (transmit 28.1260 MHz plus a small offset inside the 200 Hz window).
5. Cut the 10 m dipole wires a little long, add them to the balun, and tune with the NanoVNA for lowest SWR near 28.126 MHz. Recheck the 40 m dip afterwards, since the two dipoles interact slightly.

## Tests

1. **Power:** into the dummy load as in Phase 3. Note it in dBm; that's what the beacon reports.
2. **Harmonics:** through the attenuator into the tinySA, check the 2nd (about 56 MHz) and 3rd (about 84 MHz). **Pass:** at least 43 dB down.
3. **Frequency and timing:** WSJT-X in WSPR mode with the RTL-SDR, dial 28.1246 MHz USB. Your beacon decodes inside the window with drift 0 or ±1. If not, check the clock: WSPR needs time within about a second.
4. **On the air:** run a few hours on a day 10 m is open. Check [wsprnet.org](https://www.wsprnet.org) or [wspr.live](https://wspr.live). **Pass:** spots from 500+ miles.
5. **Hearing each other:** run each other's receiver at the same time. At your distance it isn't guaranteed, which is part of the experiment.

## The data project

Run both beacons on the same schedule for at least two weeks, then pull spots with `software/wspr-analysis/analyze.py`. Questions to answer:

- Which station gets spotted more, and does antenna type or height explain it?
- What hours is 10 m open from each location?
- How does SNR at the same receiver compare between your beacons? About an hour apart the path is nearly identical, so differences point to your stations.

**Pass:** one chart that answers at least one question, committed to `software/wspr-analysis/results/`.
