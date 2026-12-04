# Bitcoin Price Call: One Number, One Case

![make.fun competition](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)
![make.fun rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/khaliefk/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/rank.svg)
![make.fun reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/khaliefk/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/reward.svg)

Entry for the make.fun bounty [Bitcoin Price Call: One Number, One Case](https://make.fun/c/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78).

`main.py` writes one 279-character BTC/USD forecast for 21:00 WIB (14:00 UTC) on 5 December 2026 to `/output/entry.txt` (falling back to `./entry.txt` when `/output` is not writable). The call is $49,121: from the $52,238 live price below the $52,860 realized price, after the $57,748 neckline broke on 3 Dec amid NSA/CISA quantum warnings, $2.64B liquidations and 133k BTC inflows, bounces capped at $53,244 leave a break of $50,903 opening the $49,121 August 2024 low. The call is wrong if $53,244 reclaims.

## Run

```sh
python3 main.py
```

The program asserts the gate limits (UTF-8, 1–280 characters, not only whitespace), writes the entry, and prints the text with its character count. Output is deterministic across runs.
