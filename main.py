"""Write the Baccarat-inspired home recipe entry to entry.txt."""

import os
from pathlib import Path

LINES = [
    "Rouge Ambre Maison — DIY inspired-by, not a commercial copy. 30ml spray.",
    "Buy (perfumery suppliers online): fragrance oils — saffron, jasmine sambac, amberwood, ambergris accord, fir balsam, Atlas cedar, sugar cane accord, oakmoss; ambroxan, perfumer's alcohol 96%, DPG, amber spray bottle, 0.01g scale, pipettes.",
    "Concentrate 6g: ambroxan 1.20g, amberwood 1.00, saffron 0.55, jasmine 0.65, ambergris accord 0.70, fir balsam 0.50, cedar 0.45, sugar cane 0.60, oakmoss 0.20, DPG 0.15. Mix heavy first: ambroxan+DPG till clear, then amberwood, ambergris, balsam, cedar, oakmoss; rest 24h; add sugar/jasmine/saffron last (bright top). Macerate sealed/dark 14 days, shake daily.",
    "Dilute 6g + 24g perfumer's alcohol = 20% parfum. Rest 7 more days; settled when alcohol sharpness fades, saffron-jasmine glows over warm amberwood-balsam, no separation. Patch test; 2-3 sprays neck/chest, lasts 6-8h. Label/date; store cool/dark, use in 12 months. Skin-safe oils only; keep oakmoss low.",
]


def entry_text() -> str:
    """Join the recipe lines in mixing order."""
    return "\n".join(LINES)


def main() -> None:
    """Write entry.txt under MAKEFUN_OUTPUT_DIR, else the cwd."""
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd())
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(entry_text() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
