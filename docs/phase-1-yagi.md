# Phase 1: 2 m Yagi and the first direct contact

Each of you builds a 3-element 2 m tape-measure Yagi, tunes it with a NanoVNA and uses it to try a direct simplex contact.

**Pass mark:** a two-way simplex contact with no repeater, both Yagis at SWR under 1.5:1 across 144–148 MHz, and the path test written up.

The tape-measure Yagi is the WB2HOL design: light, cheap, and its elements fold when they hit something. Use the dimensions from one published build and don't mix measurements between plans:

- [NT1K's 3-element tape-measure Yagi](https://nt1k.com/vhf-3el-tape-measure-yag)
- [W9RH build instructions (PDF)](https://www.w9rh.org/wp-content/uploads/2024/01/2m-tape-measure-yagi-instructions.pdf)

## Parts (per antenna)

| Qty | Part | Notes |
| --- | --- | --- |
| 1 | Steel tape measure, 25 ft, 1 in (or 3/4 in) wide | The blade becomes the elements |
| 1 | 1/2 in Schedule 40 PVC, about 8 ft | Boom and handle |
| 3 | 1/2 in PVC cross tees (or 2 crosses + 1 tee, per your plan) | Element mounts |
| 6 | Small stainless hose clamps | |
| 1 | About 6 ft RG-58 with a connector for your radio | Most HTs are SMA |
| 1 | Short piece of stiff bare copper wire | Hairpin match |
| – | Sandpaper, heat-shrink, electrical tape | |
| 1 | Mast or tripod, 10–20 ft | For the path test |

## Build steps

1. Read your chosen plan through. Cut the PVC and dry-fit the tees.
2. Cut the reflector, driven element halves and director to the plan's lengths. Measure twice. Round corners and tape edges.
3. Sand the paint off the driven element halves where the coax attaches.
4. Clamp the elements at the plan's spacing; check they're parallel and centred.
5. Solder the coax center to one driven half and the shield to the other. Tin the steel with plenty of flux first, or use ring terminals and a screw.
6. Form the hairpin and solder it across the feed point.
7. Seal the feed point against moisture.

## Bench test with the NanoVNA

1. Calibrate (open, short, load) over 140–150 MHz at the end of the coax you'll use.
2. Hold the antenna up and away from people and metal.
3. Read SWR across 144–148 MHz. **Pass:** under 1.5:1 everywhere, lowest near 146 MHz.
4. Dip too high in frequency: driven element too short. Too low: too long. Adjust the hairpin before cutting.
5. Check the Smith chart: at 146 MHz the trace should sit near the centre (50 Ω, no reactance). Talk through why with your partner.
6. Save a screenshot of the final sweep to `hardware/` and note it in the log.

## Directional test

Use the 0B field-strength meter or a second radio's S-meter.

1. A helper keys an HT on low power about 30 m away.
2. Point the Yagi at it and note the reading; turn it 180° and note again.
3. **Pass:** a strong, clear drop off the back.

## Path test between the stations

1. Enter both locations in [HeyWhatsThat](https://www.heywhatsthat.com) and check line of sight. Note any ridges.
2. If blocked, find a higher operating spot for one or both of you.
3. Mount the Yagi with elements **vertical** (FM simplex is vertically polarized), at least 10 ft up if you can.
4. Call on 146.52 MHz (national simplex calling frequency), then move to a pre-agreed simplex frequency.
5. Swing each beam slowly to find the peak, and log it.
6. Start at full power, step down, and log the lowest power that still works.
7. Have a fallback: a repeater you both reach, or a phone call.

**Pass:** a two-way contact with signal reports both ways. If terrain won't allow it, a write-up of what you tried and what the profile shows counts. Phase 2's digipeater and Phase 3's HF link exist to get around exactly that.
