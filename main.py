import os
from pathlib import Path

ENTRY = """Ruby Roll-On (original inspired-by, not the commercial formula) — 10ml, ~25%
Saffron/jasmine over an amberwood-fir balsam spine. Buy predilutions from a perfumery supplier; pipette into a 10ml roll-on:
0.85ml ambroxan 10% in DPG (ambergris glow)
0.50ml ethyl maltol 10% in DPG (sugar-cane sweetness)
0.40ml amberwood accord 10%
0.25ml jasmine absolute 10% in jojoba
0.20ml saffron tincture 1%
0.15ml fir balsam absolute 10%
0.10ml cedarwood Atlas
0.05ml oakmoss absolute 10%
=2.50ml. Order: ambroxan+ethyl maltol first, stir till clear; then amberwood, fir, cedar, oakmoss; jasmine/saffron last. Top with 7.50ml jojoba or fractionated coconut oil; roll gently.
Macerate 14 days cool/dark, rolling daily; test days 7/14. Settled when saffron's edge softens into sweet amber, no crystals/separation (warm in hands if crystals form).
Patch-test inner elbow 24h. Wear 1-2 rolls on pulse points, don't rub; reapply after 4-6h. Store upright cool/dark; use within 6 months."""


def validate(text):
    if not 1 <= len(text) <= 1000 or not text.strip():
        raise ValueError("entry outside 1-1000 character gate")
    return text

def main():
    validate(ENTRY)
    out = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
