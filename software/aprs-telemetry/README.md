# APRS weather telemetry (Phase 2)

`wx_beacon.py` reads a BME280 and sends an APRS position-with-weather packet through Dire Wolf's KISS TCP port. It encodes the AX.25 frame itself, so it has no APRS library dependency.

## Setup on the Pi

```bash
sudo apt install direwolf python3-pip
pip install --break-system-packages smbus2 RPi.bme280
sudo raspi-config   # Interface Options > I2C > enable
i2cdetect -y 1      # BME280 shows at 77 (Adafruit) or 76
cp direwolf.conf.example ~/direwolf.conf   # edit MYCALL, PTT pin, position
direwolf -c ~/direwolf.conf
```

## Run

```bash
# Check the packet without hardware or radio:
python3 wx_beacon.py --call N0CALL-10 --lat 36.35 --lon -79.67 --dry-run --fake

# One real beacon:
python3 wx_beacon.py --call N0CALL-10 --lat 36.35 --lon -79.67 --once

# Every 30 minutes:
python3 wx_beacon.py --call N0CALL-10 --lat 36.35 --lon -79.67 --interval 1800
```

Output looks like:

```
N0CALL-10>APZCTG,WIDE2-1:!3621.00N/07940.20W_.../...g...t071h48b10153 Close the Gap WX
```

`t` is °F, `h` is humidity % (`00` = 100), `b` is pressure in tenths of hPa. The `.../...g...` fields mean "no wind sensor".

## Notes

- Positions are rounded to 2 decimal places (about 0.7 mile). Add `--ambiguity 1` or `2` to blur more.
- The script refuses intervals under 10 minutes; 30 minutes is normal for a fixed station.
- Run it as a systemd service or cron job once it works. Don't commit files with your exact coordinates.
- `APZCTG` is an experimental tocall (APZxxx range), as the APRS spec allows for homebrew software.
