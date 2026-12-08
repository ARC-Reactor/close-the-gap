# Range and antennas

The project is aimed at two stations about an hour's drive apart (roughly 40–60 miles). Range depends on the phase, because each uses a different band and mode.

## Expected range

| Phase | Setup | Typical direct range |
| --- | --- | --- |
| 1: 2 m FM simplex | HT (about 5 W) and a 3-element Yagi | 10–30 miles over average terrain; 40–60+ miles with both Yagis high or from hilltops. Line of sight, so hills matter most. |
| 2: APRS packet | Same 2 m radio and antenna | Same as above station to station; regional (100+ miles) through APRS digipeaters. |
| 3: 40 m CW, NVIS | QCX-mini (about 5 W) and a low dipole | 0–300 miles reliably in daytime, with no dead zone. At night it skips farther (500–1,500+ miles) and can skip right over each other. |
| 4: 10 m WSPR | U3S (well under 1 W) and a dipole | Hundreds to thousands of miles when the band is open. Around 10–60 miles it's unreliable without ground wave or sporadic E. |

**For about an hour apart:** 40 m NVIS is the dependable daily link. 2 m depends on terrain, so run the HeyWhatsThat path check first. APRS can get through on 2 m with a fill-in digipeater even when voice simplex can't. 10 m WSPR is for long-distance results.

If you end up 300+ miles apart, everything still works except 2 m; move 40 m skeds to late afternoon or evening.

## Antenna heights

| Antenna | Height | Support |
| --- | --- | --- |
| 2 m Yagi (Phases 1–2) | 10–20 ft; higher helps line of sight | Painter's pole, tripod with short mast, or a 20–30 ft telescoping fiberglass mast clamped to a deck or post |
| 40 m NVIS dipole (Phase 3) | 10–25 ft, on purpose | Two trees or two fiberglass poles. Above about 30 ft hurts NVIS. |
| 10 m dipole (Phase 4) | 15–30 ft | Shares the 40 m balun as a fan dipole, on the same supports |

Height is only worth chasing on 2 m, and only if a ridge is in the way. A hilltop or a portable mast for test day beats anything permanent. A guyed 30–40 ft push-up mast is the most this project would ever need.

See [rules-and-safety.md](rules-and-safety.md) for power-line, guying and lightning rules.
