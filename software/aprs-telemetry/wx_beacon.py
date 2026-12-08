#!/usr/bin/env python3
"""Close the Gap - Phase 2: BME280 weather beacon over APRS via Dire Wolf KISS TCP.

Reads temperature, humidity and pressure from a BME280 on the Pi's I2C bus, builds an
APRS position-with-weather packet, wraps it in an AX.25 UI frame and sends it to
Dire Wolf's KISS TCP port, which transmits it on 144.390 MHz.

    python3 wx_beacon.py --call N0CALL-10 --lat 36.35 --lon -79.67 --once
    python3 wx_beacon.py --call N0CALL-10 --lat 36.35 --lon -79.67 --interval 1800
    python3 wx_beacon.py --call N0CALL-10 --lat 36.35 --lon -79.67 --dry-run --fake

Position precision: --lat/--lon are rounded to 2 decimal places (about 0.7 mile) by
default. Use --ambiguity to blur further.

Starter code: tested for packet encoding only. Confirm on the air with aprs.fi.
"""
import argparse
import socket
import sys
import time

FEND, FESC, TFEND, TFESC = 0xC0, 0xDB, 0xDC, 0xDD
TOCALL = "APZCTG"  # APZxxx = experimental software, per the APRS tocall registry


# ---------- sensor ----------

def read_bme280(bus_num=1, address=0x77):
    """Return (temp_c, humidity_pct, pressure_hpa). Needs: pip install smbus2 RPi.bme280"""
    import smbus2
    import bme280
    bus = smbus2.SMBus(bus_num)
    cal = bme280.load_calibration_params(bus, address)
    s = bme280.sample(bus, address, cal)
    return s.temperature, s.humidity, s.pressure


# ---------- APRS text ----------

def aprs_lat(lat, ambiguity=0):
    hemi = "N" if lat >= 0 else "S"
    lat = abs(lat)
    deg = int(lat)
    minutes = (lat - deg) * 60
    s = f"{deg:02d}{minutes:05.2f}"
    s = _blur(s, ambiguity)
    return s + hemi


def aprs_lon(lon, ambiguity=0):
    hemi = "E" if lon >= 0 else "W"
    lon = abs(lon)
    deg = int(lon)
    minutes = (lon - deg) * 60
    s = f"{deg:03d}{minutes:05.2f}"
    s = _blur(s, ambiguity)
    return s + hemi


def _blur(s, n):
    """APRS position ambiguity: replace the last n digits with spaces (max 4)."""
    chars = list(s)
    idx = [i for i, c in enumerate(chars) if c.isdigit()][::-1][:n]
    for i in idx:
        chars[i] = " "
    return "".join(chars)


def weather_info(lat, lon, temp_c, hum, press_hpa, comment="", ambiguity=0):
    """Position report with weather data, no wind sensor ('_.../...g...')."""
    temp_f = round(temp_c * 9 / 5 + 32)
    t = f"{temp_f:03d}" if temp_f >= 0 else f"-{abs(temp_f):02d}"
    h = round(hum)
    h = "00" if h >= 100 else f"{max(h, 1):02d}"
    b = f"{round(press_hpa * 10):05d}"
    return (f"!{aprs_lat(lat, ambiguity)}/{aprs_lon(lon, ambiguity)}_"
            f".../...g...t{t}h{h}b{b}{comment}")


# ---------- AX.25 / KISS ----------

def ax25_addr(call, last=False):
    if "-" in call:
        base, ssid = call.upper().split("-", 1)
        ssid = int(ssid)
    else:
        base, ssid = call.upper(), 0
    if not (1 <= len(base) <= 6) or not (0 <= ssid <= 15):
        raise ValueError(f"bad callsign {call!r}")
    out = bytes((ord(c) << 1) for c in base.ljust(6))
    return out + bytes([0x60 | (ssid << 1) | (1 if last else 0)])


def ax25_ui_frame(src, dest, path, info):
    addrs = [dest, src] + list(path)
    frame = b"".join(ax25_addr(a, last=(i == len(addrs) - 1)) for i, a in enumerate(addrs))
    return frame + bytes([0x03, 0xF0]) + info.encode("ascii")


def kiss_wrap(frame, port=0):
    body = bytearray()
    for byte in frame:
        if byte == FEND:
            body += bytes([FESC, TFEND])
        elif byte == FESC:
            body += bytes([FESC, TFESC])
        else:
            body.append(byte)
    return bytes([FEND, (port << 4) | 0x00]) + bytes(body) + bytes([FEND])


def send_kiss(data, host, port):
    with socket.create_connection((host, port), timeout=10) as s:
        s.sendall(data)


# ---------- main ----------

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--call", required=True, help="your callsign with SSID, e.g. N0CALL-10")
    ap.add_argument("--lat", type=float, required=True)
    ap.add_argument("--lon", type=float, required=True)
    ap.add_argument("--path", default="WIDE2-1", help="comma-separated digipeater path")
    ap.add_argument("--comment", default=" Close the Gap WX")
    ap.add_argument("--ambiguity", type=int, default=0, choices=range(0, 5))
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8001, help="Dire Wolf KISS TCP port")
    ap.add_argument("--i2c-address", type=lambda x: int(x, 0), default=0x77,
                    help="BME280 address: 0x77 (Adafruit default) or 0x76 (many generic boards)")
    ap.add_argument("--interval", type=int, default=1800, help="seconds between beacons")
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="print the packet, don't send")
    ap.add_argument("--fake", action="store_true", help="use fixed sensor values (no hardware)")
    args = ap.parse_args()

    if args.interval < 600 and not args.once:
        sys.exit("Keep fixed-station beacons at 10 minutes or longer; 30 minutes is typical.")

    lat, lon = round(args.lat, 2), round(args.lon, 2)
    path = [p.strip() for p in args.path.split(",") if p.strip()]

    while True:
        temp_c, hum, press = (21.5, 48.0, 1015.3) if args.fake else read_bme280(address=args.i2c_address)
        info = weather_info(lat, lon, temp_c, hum, press, args.comment, args.ambiguity)
        frame = ax25_ui_frame(args.call, TOCALL, path, info)
        tnc2 = f"{args.call.upper()}>{TOCALL},{','.join(path)}:{info}"
        print(time.strftime("%Y-%m-%d %H:%M:%SZ", time.gmtime()), tnc2, flush=True)
        if args.dry_run:
            print("KISS:", kiss_wrap(frame).hex(" "))
        else:
            send_kiss(kiss_wrap(frame), args.host, args.port)
        if args.once or args.dry_run:
            break
        time.sleep(args.interval)


if __name__ == "__main__":
    main()
