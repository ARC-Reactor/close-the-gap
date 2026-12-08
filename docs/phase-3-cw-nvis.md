# Phase 3: 40 m CW transceiver and NVIS dipole

Each of you builds a [QRP Labs QCX-mini](https://qrp-labs.com/qcxmini), a 5 W single-band CW transceiver kit with built-in alignment tools, and puts up a low 40 m dipole for NVIS (near-vertical incidence skywave: the signal goes almost straight up and comes back within a few hundred miles). An hour's drive is exactly NVIS range, and it gets around hills that block 2 m.

**Pass mark:** a two-way CW contact on 40 m with signal reports, name and location exchanged, plus a clean harmonic check on each rig.

Order the **40 m** version. An 80 m build works better for NVIS on winter evenings, and Technicians have CW there too (3.525–3.600 MHz). Do **not** use the radio's WSPR mode on 40 m or 80 m.

## Parts (per station)

| Qty | Part | Notes |
| --- | --- | --- |
| 1 | QCX-mini kit, 40 m | [QRP Labs shop](https://shop.qrp-labs.com/qcxmini) |
| 1 | QCX-mini enclosure | Recommended |
| 1 | 25 MHz TCXO | Optional; better stability |
| 1 | 12–13.8 V DC supply, 1 A+, 2.1 mm plug | Full 5 W needs about 13.8 V |
| 1 | Paddle or straight key, 3.5 mm | Or your Phase 0 Pico keyer |
| 1 | Earbuds or headphones | |
| 1 | 50 Ω dummy load | QRP Labs 20 W kit |

### NVIS dipole

| Qty | Part | Notes |
| --- | --- | --- |
| 2 | 35 ft lengths of 14 AWG insulated stranded wire | Cut long, trim to tune |
| 1 | 1:1 balun / center insulator with BNC (DX Engineering DXE-LPB1-B) | Reused in Phase 4 |
| 2 | End insulators + rope | |
| 1 | 50 ft RG-8X, BNC both ends | |
| 2–3 | Supports 10–25 ft high | Trees, fiberglass poles |

## Build steps: radio

1. Download the current QCX-mini assembly manual from QRP Labs and read it through. Printed instructions aren't included.
2. Inventory every part. Sort resistors with the multimeter.
3. Build in the manual's order; compare each section to the photos.
4. Wind toroids to the exact turn counts (one turn = one pass through the centre). Strip enamel fully where soldered; check each winding for continuity.
5. Inspect every joint with a magnifier for bridges and cold joints.
6. **First power-up:** current-limited supply (a few hundred mA) or a fuse. Check current draw against the manual before connecting a key or antenna.
7. **Alignment:** use the built-in signal generator and test tools as the manual describes. Peak the receive filter and adjust for best unwanted-sideband rejection.

## Build steps: NVIS dipole

1. Starting length: 468 / MHz = total feet, so about 66 ft (33 ft per leg) at 7.06 MHz. Start each leg at 35 ft.
2. Attach legs to the balun and end insulators to the far ends.
3. Hang it flat, 10–25 ft up. Low on purpose: it sends more signal straight up.
4. Sweep 6.9–7.3 MHz with the NanoVNA. Trim both legs equally, a few inches at a time, until SWR is lowest near 7.04 MHz. Under 2:1 is fine.

## Tests before going on the air

1. **Power output:** into the dummy load, with a wattmeter or a scope (P = V²peak / (2 × 50)). **Pass:** about 4–5 W at 13.8 V.
2. **Harmonics:** dummy load through a 30–40 dB attenuator into the tinySA. Compare 7 MHz with the 2nd (about 14 MHz) and 3rd (about 21 MHz) harmonics. **Pass:** each at least 43 dB below the fundamental. If not, recheck the low-pass filter toroids and capacitors.
3. **Frequency:** confirm on an SDR that you're where the display says.
4. **Receiver:** listen on 40 m in daytime. **Pass:** CW stations heard; signals peak cleanly as you tune.

## On-air tests

1. **Reverse Beacon Network:** call CQ slowly a few times and check [reversebeacon.net](https://www.reversebeacon.net). **Pass:** at least one spot.
2. **Sked:** NVIS on 40 m works best in daylight. Late morning to mid-afternoon, between 7.035 and 7.060 MHz. Stay off 7.030 MHz (QRP calling).
3. Call each other by callsign. Exchange RST, name and location. 10 WPM or less is fine.
4. Try again at night. The skip zone may make it impossible, which is a good propagation lesson and the case for an 80 m radio later.

**Pass:** a complete two-way CW contact, logged by both of you.
