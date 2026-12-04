"""Bitcoin Price Call entry: writes one forecast text to /output/entry.txt."""

import os

ENTRY = (
    "BTC $49,121 at 21:00 WIB (14:00 UTC) 5 Dec 2026. "
    "Dec 3 close 51,956 < 52,860 realized; 57,748 base broke: "
    "57,748-9,500=48,248, Aug24 low 49,121 above it. "
    "Bounce highs 54,382, 53,244; 133k BTC to exchanges Dec 3. "
    "Thin Sat, no ETF bid: 50,990 retest breaks. "
    "Wrong on close >54,382."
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
