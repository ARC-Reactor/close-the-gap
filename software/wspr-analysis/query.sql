-- Run at https://db1.wspr.live/?query=... (append FORMAT CSVWithNames for CSV)
-- band is the MHz value: 28 = 10 m. Always filter by time and band.
SELECT time, tx_sign, rx_sign, distance, snr
FROM wspr.rx
WHERE tx_sign IN ('N0CALL', 'N1CALL')
  AND band = 28
  AND time > now() - INTERVAL 14 DAY
ORDER BY time
