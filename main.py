#!/usr/bin/env python3
"""Kitchen Perfumery: The Inspired-by Santal 33 Formula

A kitchen-table sandalwood perfume formula with ratios, resting and safety notes.
"""
import os

TEXT = "Kitchen Santal, inspired-by (not the original): in a clean 10 ml amber bottle mix 6 ml perfumer's alcohol, 1.2 ml sandalwood oil, 0.6 ml cedarwood, 0.4 ml cardamom, 0.3 ml iris butter, 0.2 ml violet leaf, 0.15 ml leather accord, 0.1 ml ambroxan solution and 1.05 ml distilled water. Shake, rest 14 days in the dark, shake daily, then filter. Patch-test first; keep away from eyes and flames."
assert len(TEXT) + 1 <= 1000


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-24: re-ran locally, output verified.
