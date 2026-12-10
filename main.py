#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call (u-bryanphan-btc-tomorrow-...-ce5a0d76).

Writes one sentence to /output/entry.txt: an exact BTC/USD close call for
Dec 11, 2026 and the single catalyst behind it.

Call, grounded in live data at build time (Dec 10, 2026 ~00:40 UTC):
  - BTC ~$50,125-50,580, Dec 9 close $49,342, Dec 9 high $51,100, Dec 9 low
    $46,831 (Finnhub/CoinGlass/CoinGecko).
  - US Nov CPI due Dec 10 13:30 UTC: consensus headline -0.1% m/m
    (Bloomberg median), core +0.2% m/m, 3.7% y/y (Bybit preview, Kalshi).
  - Spot BTC ETFs: +$632.01m net inflows over Dec 7-8 ($213.88m + $418.13m,
    largest single day since Oct 21; FBTC $298.19m, IBIT $135.86m) after
    $7bn+ of outflows over six weeks (SoSoValue via TradingView/Decrypt).
  - Dec 9 short squeeze: $422.3m liquidated in 24h, 79.9% shorts; BTC
    $247.74m, 90.7% shorts ($224.71m) (CoinGlass).
  - On-chain realised price ~$51,570 is the next wall above (task brief).

Thesis: a soft CPI print extends the post-Fed short squeeze through Dec 9's
$51,100 high, but the close stalls just under the $51,570 realised-price
wall, so $51,250 is the call. Standard library only, deterministic, no
network at grade time.
"""

import os

ENTRY = (
    "BTC closes Dec 11 at $51,250: soft CPI (-0.1% m/m) and $632m of ETF "
    "inflows squeeze shorts past Dec 9's $51,100 high, stalling under "
    "the $51,570 wall."
)

MAX_CHARS = 160


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}"
    assert "\n" not in text, "entry must be a single line"
    assert text.endswith("."), "entry must end with a period"
    assert text.count(". ") == 0, "entry must be one sentence (no mid-text period)"
    assert text == text.encode("utf-8").decode("utf-8"), "entry must be valid UTF-8"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
