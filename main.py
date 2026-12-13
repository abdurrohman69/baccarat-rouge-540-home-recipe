#!/usr/bin/env python3
"""Baccarat Rouge 540 home recipe: an original inspired-by blend.

Built from the public notes only (saffron/jasmine top, amberwood/
ambergris heart, fir balsam/cedar/sugar cane/ambroxan/oakmoss base),
not the commercial formula. The recipe is data: nine materials whose
volumes must sum to exactly 6.0 ml of concentrate for a 30 ml bottle
at 20% EDP, diluted with 24.0 ml of perfumer's alcohol. Gate:
 /output/entry.txt, 1..1000 characters. Stdlib only.
"""

import os
import sys

LIMIT = 1000
DEST = "/output/entry.txt"
CONCENTRATE_ML = 6.0
ALCOHOL_ML = 24.0

# (material as written in the entry, ml of concentrate). Pre-diluted
# stocks (10%/20%) are what a home blender can actually measure;
# ethyl maltol carries the burnt-sugar facet and is capped so the
# sugar glows instead of turning to candy; low-atranol oakmoss is a
# trace anchor kept small for supplier/IFRA limits.
TOP = (("saffron 10%", 0.60), ("jasmine 10%", 0.90))
HEART = (("amberwood accord", 1.20), ("ambergris 10%", 0.60))
BASE = (
    ("fir balsam", 0.45),
    ("cedarwood", 0.60),
    ("ethyl maltol 10% (sugar-cane)", 0.45),
    ("ambroxan 20%", 1.00),
    ("oakmoss low-atranol 10%", 0.20),
)
LAYERS = (("top", TOP), ("heart", HEART), ("base", BASE))


def layer_text(materials):
    return ", ".join(f"{name} {ml:.2f}ml".replace("0.", ".", 1)
                     if ml < 1 else f"{name} {ml:.2f}ml"
                     for name, ml in materials)


def check_formula():
    total = sum(ml for _, mats in LAYERS for _, ml in mats)
    if abs(total - CONCENTRATE_ML) > 1e-9:
        raise ValueError(f"parts sum to {total}ml, not {CONCENTRATE_ML}ml")
    # Amberwood + ambroxan is the spine and must outweigh any other
    # single material, or the blend loses the BR540 signature.
    spine = dict(HEART)["amberwood accord"] + dict(BASE)["ambroxan 20%"]
    if spine < 2.0:
        raise ValueError("amberwood/ambroxan spine too weak")
    if dict(BASE)["ethyl maltol 10% (sugar-cane)"] > 0.45:
        raise ValueError("ethyl maltol uncapped: sugar turns to candy")
    return total


def build_entry():
    check_formula()
    top, heart, base = (layer_text(mats) for _, mats in LAYERS)
    return (
        "Inspired-by, not the commercial formula: saffron/jasmine "
        "flare over amberwood; burnt sugar melts into fir, cedar and "
        "ambroxan. For 30ml at 20% EDP, 6.0ml concentrate from a "
        f"perfumery supplier: top {top}; heart {heart}; base {base}. "
        "Amberwood+ambroxan = spine; ethyl maltol capped so sugar "
        "glows, not candy. Blend base, heart, top; rest 48h. Add "
        "24.0ml perfumer's alcohol (96%), macerate amber/dark 6 "
        "weeks, shake daily week one, then weekly; chill-filter, "
        "rest 48h. Settled when a week-six blotter is one amber "
        "glow, not separate saffron/sugar. Wear two sprays, "
        "chest/neck, unrubbed. Safety: ventilate, gloves; flammable, "
        "no flame/heat; never wear undiluted or exceed supplier/IFRA "
        "limits (oakmoss especially); patch-test inner elbow 24h, "
        "avoid eyes/broken skin; store cool, dark, upright, from "
        "children."
    )


def check(text):
    # Process and safety are scored criteria, not decoration.
    for clause in ("macerate amber/dark 6 weeks", "patch-test",
                   "flammable", "never wear undiluted",
                   "not the commercial formula"):
        if clause not in text:
            raise ValueError(f"entry lost its {clause!r} clause")
    if not text.strip():
        raise ValueError("empty entry")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} chars, limit is {LIMIT}")
    if "\n" in text:
        raise ValueError("entry must be one line")
    return text


def main():
    dest = os.environ.get("ENTRY_OUTPUT", DEST)
    entry = check(build_entry())
    folder = os.path.dirname(dest)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(entry)
    with open(dest, encoding="utf-8") as fh:
        if fh.read() != entry:
            raise ValueError("written entry does not match formula")
    for name, mats in LAYERS:
        ml = sum(v for _, v in mats)
        print(f"{name:5s} {ml:.2f}ml  {layer_text(mats)}")
    print(f"wrote {len(entry)} chars to {dest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
