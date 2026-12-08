# Phase 2: Packet and APRS station with a sensor

Each of you builds a radio interface by hand and connects it to a Raspberry Pi running [Dire Wolf](https://github.com/wb2osz/direwolf), the software TNC (packet modem). You add a BME280 sensor that reports over the air.

**Pass mark:** each station beacons position and sensor telemetry on APRS, and you exchange APRS messages acknowledged directly, with no internet in the path.

Starter code: [../software/aprs-telemetry/](../software/aprs-telemetry/). Interface notes and photos: `hardware/phase2-radio-interface/`.

## Which Pi

A Pi 5 is more than this needs. A **Pi 4 (2 GB)** is the sweet spot; a Pi 3B+ is fine; a Pi Zero 2 W handles the APRS station alone (it needs a USB OTG adapter for the sound card and is too weak for WSJT-X in Phase 4). An old Linux laptop also works.

## Parts (per station)

| Qty | Part | Notes |
| --- | --- | --- |
| 1 | Raspberry Pi (see above) with power supply and microSD card | |
| 1 | USB sound card, CM108-type | |
| 2 | 600:600 Ω audio isolation transformers (Triad TY-145P) | Receive and transmit; stops ground-loop hum |
| 1 | 10 kΩ trimmer | Transmit audio level |
| 1 | 10 µF electrolytic + 0.1 µF ceramic | DC block on the mic line |
| 1 | PC817 or 4N25 optocoupler + 330 Ω resistor | PTT from a Pi GPIO pin, isolated |
| 1 | Radio cable or connector for your rig | Model-specific; not in the parts list |
| 2 | 3.5 mm stereo plugs, shielded audio cable | |
| 1 | Perfboard + enclosure | |
| 1 | BME280 breakout (I2C) | |
| – | Clip-on ferrite chokes | On audio and USB cables |

## Build steps

1. **Pinout.** Look up your radio's data or mic connector: receive audio, transmit audio (mic), PTT, ground. Many HTs share PTT and mic on one conductor; use a published interface schematic for your model if so.
2. **Receive path.** Radio speaker/data-out → transformer → sound card mic input.
3. **Transmit path.** Sound card headphone out → second transformer → 10 kΩ trimmer (level) → 10 µF capacitor → radio mic input.
4. **PTT.** Pi GPIO → 330 Ω → optocoupler LED. Optocoupler transistor between the radio's PTT line and ground.
5. Build on perfboard in a small box. Ferrites on the cables near the box.
6. **Software.** Install Dire Wolf. Configure callsign with SSID (for example `-10`), the sound card, and PTT on your GPIO pin.
7. **Sensor.** BME280 to the Pi's I2C pins (3.3 V, GND, SDA, SCL). Run the telemetry script, which sends through Dire Wolf's KISS TCP port (8001 by default).
8. Position beacon every 30 minutes on 144.390 MHz (North American APRS) with path `WIDE2-1`.

## Tests

1. **Receive level.** On 144.390 MHz, watch Dire Wolf decode. Adjust radio volume and the Pi mixer so most stations show an audio level around 50. **Pass:** steady decodes.
2. **PTT.** Use Dire Wolf's calibration-tone option into a dummy load or on low power. The radio keys and unkeys cleanly.
3. **Transmit level.** Listen on a second radio. Raise the trimmer until tones are clear, not distorted, then back off slightly. Overdriving is the most common cause of failed decodes.
4. **Bench loopback.** Each station decodes its own packets on a second receiver or the RTL-SDR running Dire Wolf.
5. **On the air.** Beacon and find it on [aprs.fi](https://aprs.fi). Check the raw packets view for which digipeaters and iGates heard you.
6. **Station to station.** Send each other APRS messages. **Pass:** acknowledged, and the raw packet shows it went direct or via a digipeater, with no internet gateway between you.
7. **Sensor.** **Pass:** telemetry on aprs.fi matches a reference thermometer within about 1–2 °F.

## If the direct path doesn't work

One of you runs Dire Wolf as a fill-in digipeater (repeats `WIDE1-1`) at the higher location. Retest, and trace a raw packet on aprs.fi together to see exactly which station repeated it.

## Stretch goals

- Swap the Pi and Dire Wolf for a microcontroller modem (for example the open-source MicroModem) and compare decode rates.
- Plot your two sensors side by side in Python.
