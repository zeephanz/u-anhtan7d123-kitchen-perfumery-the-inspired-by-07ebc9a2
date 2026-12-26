import os
from pathlib import Path

ENTRY = """Kitchen Santal - 10.00 g concentrate, bottled at 18%
Top: cardamom CO2 0.30 g; violet leaf absolute (10% in DPG) 0.40 g
Heart: orris butter (15% irones) 0.25 g; Iso E Super 1.55 g; cypriol (papyrus) oil 0.45 g
Base: Sandalore 2.60 g; Ebanol 1.15 g; Javanol 0.35 g; Virginia cedarwood 1.20 g; Ambroxan 0.85 g; leather accord (10% in DPG) 0.90 g
Total: 10.00 g. Weigh base, then heart, then top into amber glass on a 0.01 g scale; swirl until clear and rest the concentrate 48 hours.
Dilution: 1.80 g concentrate + 8.20 g perfumer's ethanol = 10.00 g at 18% w/w. Seal, macerate dark 3 weeks, shake weekly; chill 24 hours and paper-filter only if hazy.
Patch test: one spray on the inner elbow, wait 24 hours, stop if redness or itch appears. Keep the cardamom and violet leaf at these levels, avoid eyes and broken skin, and keep the flammable ethanol away from flame.
Reads creamy sandalwood first, then dry cedar, iris powder and a soft, faintly smoky leather trail.
"""


def validate(entry: str) -> str:
    assert 1 <= len(entry) <= 1000, "entry must be 1-1000 characters"
    assert "10.00 g" in entry and "18%" in entry, "formula totals missing"
    assert "Patch test" in entry, "safety note missing"
    return entry


def main() -> None:
    validate(ENTRY)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
