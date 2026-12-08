# Hardware

One folder per homebrew build. For each one, commit:

- `schematic.*`: the circuit you actually built (a hand drawing photo is fine; KiCad if you want to learn it)
- `photos/`: build progress and the finished unit
- `measurements.md`: test results against the pass marks in the phase doc (tone frequency, SWR sweep, audio levels, harmonic levels)

Kit builds (QCX-mini, U3S) don't need schematics here; just add photos and measurements under a new folder such as `qcx-mini-<call>/`.

| Folder | Build | Phase doc |
| --- | --- | --- |
| `0a-practice-oscillator/` | 555 code practice oscillator | [phase-0](../docs/phase-0-warmup.md) |
| `0b-field-strength-meter/` | Diode RF field-strength meter | [phase-0](../docs/phase-0-warmup.md) |
| `phase2-radio-interface/` | Isolated sound-card interface with opto PTT | [phase-2](../docs/phase-2-aprs.md) |
