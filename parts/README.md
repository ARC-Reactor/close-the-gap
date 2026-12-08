# Parts and orders

[parts-list.csv](parts-list.csv) holds every part for **both stations**: supplier, phase, quantity to order, unit price, link and notes. It's grouped by supplier so each group is one checkout. The `phase` column shows where each part is first used (`Tools` = used throughout).

Prices were gathered in November 2026. `price_status` is `Verified` where the price was confirmed on the seller's page, `Estimate` otherwise (44 of 61 lines). Check every cart before paying. Shipping and tax are not included.

## Totals (both stations)

| Order | Subtotal |
| --- | --- |
| DigiKey (electronic parts and basic tools) | $578.22 |
| DX Engineering (coax, balun, wire, insulators) | $333.94 |
| QRP Labs (QCX-mini, U3S, dummy loads, GPS) | $331.48 |
| R&L Electronics (NanoVNA, tinySA, attenuator) | $185.00 |
| RTL-SDR Blog store | $100.00 |
| PINE64 (soldering irons) | $51.98 |
| Home Depot / Harbor Freight | $34.60 |
| Local hardware store | $15.00 |
| **Total** | **$1,630.22** |

| Phase | Subtotal |
| --- | --- |
| Tools | $171.98 |
| 0 | $173.34 |
| 1 | $164.60 |
| 2 | $338.88 |
| 3 | $641.44 |
| 4 | $139.98 |

Recompute after editing the CSV:

```bash
python3 -c "import csv;r=list(csv.DictReader(open('parts/parts-list.csv')));print(round(sum(float(x['line_total_usd']) for x in r),2))"
```

## Notes

- **Shared test gear:** one NanoVNA and one tinySA for both stations, passed back and forth. Buy two of each if that's impractical.
- **Raspberry Pi:** the list prices a Pi 5, but a Pi 4 (2 GB) is plenty, and a Pi you already own (3B+ or newer) or a Linux laptop works. Skipping the Pi and its supply saves about $160.
- **QCX-mini price:** the QRP Labs store listing showed $69; one shop page showed $57.79. Confirm in the cart.
- **1N34A diode:** DigiKey has little stock, so the list uses a 1N5711 Schottky. Jameco #2220533 has the real 1N34A.
- **Balun reuse:** in Phase 4, add the 10 m wires to the Phase 3 balun as a fan dipole rather than buying a second one.
- **Not listed:** the Phase 2 radio cable, which depends on each radio model; 9 V batteries; rope tie-offs and mast hardware.
