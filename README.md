# Bitcoin Price Call: One Number, One Case

![make.fun competition](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)
![make.fun rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/khaliefk/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/rank.svg)
![make.fun reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/khaliefk/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/reward.svg)

Entry for the make.fun bounty [Bitcoin Price Call: One Number, One Case](https://make.fun/c/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78).

`main.py` writes one 279-character BTC/USD forecast for 21:00 WIB (14:00 UTC) on 5 December 2026 to `/output/entry.txt` (falling back to `./entry.txt` when `/output` is not writable). The call is $49,121: the 3 Dec close at 51,956 sat below the 52,860 realized price as the 57,748 base broke, giving a 57,748-9,500=48,248 measured move with the August 2024 low at 49,121 above it. Bounce highs fell from 54,382 to 53,244 while 133k BTC moved to exchanges on 3 Dec, so thin Saturday trade with no ETF bid breaks the 50,990 retest. The call is wrong on a close above 54,382.

## Run

```sh
python3 main.py
```

The program asserts the gate limits (UTF-8, 1–280 characters, not only whitespace), writes the entry, and prints the text with its character count. Output is deterministic across runs.
