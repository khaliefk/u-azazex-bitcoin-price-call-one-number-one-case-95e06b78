"""Bitcoin Price Call entry: writes one forecast text to /output/entry.txt."""

import os

ENTRY = (
    "BTC $49,121 at 21:00 WIB (14:00 UTC) 5 Dec 2026. "
    "At $52,238, below $52,860 realized price, $57,748 neckline broke "
    "3 Dec via NSA/CISA quantum warnings, $2.64B liquidations, 133k BTC "
    "inflows. Bounces cap $53,244; break $50,903, open $49,121 Aug 2024 "
    "low. Wrong if $53,244 reclaims."
)


def main() -> None:
    text = ENTRY
    assert isinstance(text, str)
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside 1..280"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")

    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out = "./entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)

    print(text)
    print(f"chars={len(text)} bytes={len(text.encode('utf-8'))} out={out}")


if __name__ == "__main__":
    main()
