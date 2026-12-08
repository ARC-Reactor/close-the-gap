# Pico Morse keyer (Phase 0C)

MicroPython starter for the Phase 0C build: sends your callsign on boot, then works as an iambic keyer.

## Wiring

| Pico pin | Connects to |
| --- | --- |
| GP15 | LED (via 330 Ω) to GND |
| GP14 | Active 3.3 V buzzer to GND |
| GP13 | Optional: 1 kΩ to PN2222A base; collector/emitter in series with the 0A oscillator's key line |
| GP16 | Dit button or paddle to GND |
| GP17 | Dah button or paddle to GND |
| GND | Common ground |

## Use

1. Flash MicroPython to the Pico (hold BOOTSEL, plug in, drop the `.uf2` from micropython.org).
2. Open `main.py` in Thonny, set `CALLSIGN` and `WPM`, and save it to the Pico as `main.py`.
3. Reset the Pico: it sends your callsign, then responds to the paddles.

## Ideas for extending it

- A third button to cycle through stored messages (`CQ CQ DE N0CALL K`).
- A potentiometer on an ADC pin for speed control.
- Iambic mode B (one extra opposite element when both paddles are released mid-squeeze).
- Farnsworth timing for learning: characters at 18 WPM, wider gaps.
