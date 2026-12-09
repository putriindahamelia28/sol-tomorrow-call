"""One-line SOL price call for Thursday 10 December 2026.

Baked literal: SOL spot $62.70, +6.46% 24h, CoinGecko ~15:16 UTC 9 Dec 2026.
Kit anchor: makefun anchor 3ae7be0ae9c10f5ca36cbdf4fdb58b59da619448 round 34676831

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR if set).
Deterministic: stdlib only, no network, no randomness, no runtime date.
# Single source of truth: ENTRY below is the whole submission text.
"""

import os

ENTRY = "SOL prints $66.80 on Thursday 10 December as dealers buy spot to hedge upside calls sold into today's 6.5% rip, lifting price through $65."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = "./output"
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
