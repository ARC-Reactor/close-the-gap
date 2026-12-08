# Phase 0: Warm-up builds

Three small builds, each one a tool you'll use later. They teach through-hole soldering, reading a schematic, breadboarding and basic microcontroller code.

**Pass mark:** both of you finish all three, and each build works on the first power-up or after a fix you found yourself.

Parts are in [../parts/parts-list.csv](../parts/parts-list.csv) (Phase 0). Put photos and your as-built schematics in `hardware/0a-practice-oscillator/` and `hardware/0b-field-strength-meter/`.

## 0A. Code practice oscillator (555 timer)

You'll use this to learn Morse for Phase 3.

### Parts

| Qty | Part | Notes |
| --- | --- | --- |
| 1 | NE555 timer IC + 8-pin DIP socket | The socket protects the chip while you learn |
| 1 | 1 kΩ resistor (R1) | |
| 1 | 10 kΩ potentiometer (R2) + 1 kΩ fixed resistor in series | Sets the pitch |
| 1 | 0.1 µF ceramic capacitor (C1) | Timing capacitor |
| 1 | 0.01 µF ceramic capacitor | Pin 5 to ground, for stability |
| 1 | 10 µF electrolytic capacitor (16 V+) | Couples output to speaker |
| 1 | 100 Ω potentiometer or resistor | Volume |
| 1 | Small 8 Ω speaker | |
| 1 | 3.5 mm stereo jack | For a straight key or paddle |
| 1 | 9 V battery clip + battery | |
| 1 | Perfboard (about 5 × 7 cm) | |
| 1 | Straight key or cheap paddle | |

A ready-made 555 "Morse code practice oscillator" kit is fine too.

### Steps

1. Draw the 555 astable circuit by hand before building. Pins 8 and 4 to +9 V, pin 1 to ground.
2. R1 between +9 V and pin 7. R2 (pot + 1 kΩ) between pin 7 and pins 6/2, which are tied together.
3. C1 from pins 6/2 to ground; the 0.01 µF from pin 5 to ground.
4. Pin 3 through the 10 µF capacitor (+ side toward pin 3), then the volume control, then the speaker to ground.
5. Wire the key jack in series with the +9 V lead, so pressing the key powers the oscillator.
6. Breadboard it first. Once it works, move it to perfboard and solder it.

### Test

- With the battery out, check for shorts between +9 V and ground. The meter should not beep.
- Key down: a steady tone, around 400–700 Hz with these parts. Check with a phone tuner or spectrum app.
- Turn R2: the pitch changes smoothly. A good CW practice tone is 600–700 Hz.
- **Pass:** a clean tone that starts and stops instantly with the key.

## 0B. RF field-strength meter

A simple detector that shows when RF is present. You'll use it on antennas in Phase 1 and transmitters in Phase 3.

### Parts

| Qty | Part | Notes |
| --- | --- | --- |
| 1 | 1N34A germanium diode, or 1N5711 Schottky | Germanium turns on at a lower voltage, so it's more sensitive; the 1N5711 is the easy-to-find substitute |
| 1 | 0.01 µF ceramic capacitor | Filters RF to DC |
| 1 | 100 kΩ resistor | Load across the output |
| 1 | 50–100 µA analog meter, or your multimeter on DC mV | |
| 1 | Telescoping whip or 50 cm stiff wire | Pickup antenna |
| 1 | Small project box | |

### Steps

1. Connect the whip to the diode's anode.
2. From the cathode, connect the 0.01 µF capacitor and the 100 kΩ resistor, both to ground.
3. Meter (+) to the cathode side, (–) to ground.
4. Mount it in the box with the whip on top. Keep leads short.

### Test

- HT on low power on a simplex frequency, into its own antenna, about 30 cm from the whip. Key up briefly with your callsign.
- The meter deflects. Move the HT closer and farther: the reading rises and falls.
- **Pass:** a clear reading that changes with distance. Note the farthest distance that still reads; that's your baseline.

## 0C. Raspberry Pi Pico Morse keyer

Your first microcontroller build. Starter code is in [../firmware/pico-keyer/](../firmware/pico-keyer/).

### Parts

| Qty | Part | Notes |
| --- | --- | --- |
| 1 | Raspberry Pi Pico (or Pico W) with headers | Solder the headers yourself |
| 1 | Half-size breadboard + jumpers | |
| 1 | Active piezo buzzer (3.3 V) | |
| 1 | LED + 330 Ω resistor | |
| 2 | Tactile pushbuttons (dit and dah), or a paddle + 3.5 mm jack | |
| 1 | 2N2222/PN2222A transistor + 1 kΩ resistor | Optional: keys the 0A oscillator |
| 1 | USB cable | |

### Steps

1. Flash MicroPython onto the Pico and open Thonny.
2. Blink the LED to confirm the toolchain works.
3. Write a function that sends text as Morse on the LED and buzzer. Standard timing: dah = 3 dits; gap between elements = 1 dit, between letters = 3, between words = 7. Dit length (ms) = 1200 / WPM.
4. Send your callsign at 15 WPM on boot.
5. Add the two buttons on GPIO inputs with internal pull-ups and turn the Pico into an iambic keyer.
6. Optional: drive the transistor from a GPIO pin through 1 kΩ to key the 0A oscillator.

### Test

- Record the callsign beacon on a phone and decode it with a Morse decoder app at 15 and 20 WPM.
- Swap code: each of you sends the other a short recorded message, decoded by ear.
- **Pass:** clean, decodable Morse at a set WPM, and a keyer that works from the buttons.
