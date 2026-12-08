# Phase 2 radio interface

Signal path (per station):

```
Radio RX audio ──► TY-145P ──► USB sound card MIC in
USB sound card OUT ──► TY-145P ──► 10 kΩ trimmer (level) ──► 10 µF ──► Radio MIC in
Pi GPIO ──► 330 Ω ──► PC817 LED │ PC817 transistor: Radio PTT ──► GND
```

Record here which radio you interfaced, its connector pinout, and the GPIO pin you used for PTT (it must match `PTT GPIO` in `direwolf.conf`).
