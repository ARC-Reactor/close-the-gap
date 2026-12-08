# Close the Gap

A two-station ham radio build project for two Technician-class licensees about an hour apart (roughly 40–60 miles). Each person builds their own station piece by piece, and every build is tested against the other station. Each phase ends with an on-air milestone you can only hit together.

The goals are practical microelectronics skills (soldering, kit building, microcontrollers, RF measurement) and real on-air use of what you build.

## Phases

| Phase | Goal | Main build | Time | Doc |
| --- | --- | --- | --- | --- |
| 0 | Soldering and microcontroller basics | 555 code practice oscillator, RF field-strength meter, Pico Morse keyer | 2–3 weekends | [phase-0-warmup](docs/phase-0-warmup.md) |
| 1 | First direct 2 m contact | 3-element 2 m tape-measure Yagi, tuned with a NanoVNA | 2–3 weekends | [phase-1-yagi](docs/phase-1-yagi.md) |
| 2 | Exchange data by radio | Raspberry Pi APRS station with a homebrew radio interface and a sensor | 3–5 weekends | [phase-2-aprs](docs/phase-2-aprs.md) |
| 3 | First CW contact on HF | QRP Labs QCX-mini 40 m CW transceiver and an NVIS dipole | 4–6 weekends | [phase-3-cw-nvis](docs/phase-3-cw-nvis.md) |
| 4 | Measure propagation | QRP Labs U3S 10 m WSPR beacon and data analysis | 2–3 weekends, then ongoing | [phase-4-wspr](docs/phase-4-wspr.md) |

Total time at a few hours a weekend: roughly six months. Estimated parts cost for both stations: about $1,630 (see [parts/](parts/)).

## Start here

1. Read [docs/rules-and-safety.md](docs/rules-and-safety.md). The Technician privilege limits shape what each phase does.
2. Check the parts list in [parts/parts-list.csv](parts/parts-list.csv) and place the orders described in [parts/README.md](parts/README.md).
3. Work through the phases in order. Don't start the next phase until both stations pass the current one.
4. Log every on-air attempt, including failures, in [logs/station-log.csv](logs/station-log.csv).
5. Track progress with the checklist below, or open a "Phase checklist" issue for each phase.

## Phase checklist

- [ ] Phase 0: oscillator, field-strength meter and Pico keyer all pass (both stations)
- [ ] Phase 1: both Yagis under 1.5:1 SWR; simplex contact or path write-up
- [ ] Phase 2: APRS messages acknowledged station to station; telemetry on aprs.fi
- [ ] Phase 3: harmonic checks pass; two-way CW contact on 40 m
- [ ] Phase 4: harmonic checks pass; spots beyond 500 miles; comparison chart shared

## Repository layout

```
close-the-gap/
├── README.md                  You are here
├── docs/
│   ├── how-we-work.md         Pairing, weekly sked, logging habits
│   ├── rules-and-safety.md    Part 97 limits, RF exposure, masts, lightning
│   ├── range-and-antennas.md  What range to expect per phase; antenna heights
│   ├── phase-0-warmup.md      … through phase-4-wspr.md
│   └── kids-intro.md          A plain-language intro for a young builder
├── parts/
│   ├── parts-list.csv         Every part, supplier, phase, qty, price, link
│   └── README.md              How to batch the orders, totals, caveats
├── logs/
│   ├── station-log.csv        On-air log template (UTC)
│   └── README.md
├── hardware/                  Schematics, photos, measurements per build
├── firmware/pico-keyer/       MicroPython Morse beacon and iambic keyer (Phase 0C)
├── software/
│   ├── aprs-telemetry/        BME280 to APRS via Dire Wolf KISS (Phase 2)
│   └── wspr-analysis/         Pull and compare WSPR spots (Phase 4)
└── .github/ISSUE_TEMPLATE/    Phase checklist issue template
```

## Callsigns and privacy

The code and docs use `N0CALL` as a placeholder. Callsigns and grid squares are public by design in amateur radio, but keep exact home addresses, coordinates finer than a 4-character grid, and anything about minors out of commits. Set your own callsign in local config files listed in [.gitignore](.gitignore) rather than committing them, if you prefer.

## License

- Code (`firmware/`, `software/`): MIT, see [LICENSE](LICENSE).
- Docs and hardware notes: CC BY-SA 4.0, see [LICENSE-docs.md](LICENSE-docs.md).

## Key references

- [QRP Labs QCX-mini](https://qrp-labs.com/qcxmini) and [Ultimate3S](https://qrp-labs.com/ultimate3/u3s.html)
- [NT1K tape-measure Yagi](https://nt1k.com/vhf-3el-tape-measure-yag) and [W9RH build instructions (PDF)](https://www.w9rh.org/wp-content/uploads/2024/01/2m-tape-measure-yagi-instructions.pdf)
- [Dire Wolf](https://github.com/wb2osz/direwolf)
- [wspr.live](https://wspr.live), [aprs.fi](https://aprs.fi), [Reverse Beacon Network](https://www.reversebeacon.net), [HeyWhatsThat](https://www.heywhatsthat.com)
